"""One month: the twelve steps of the data model, section 6, always in the same order (REQ-181).

In this sprint the plans, purchases and jobs are held as they were at the start. Steps 1 to 4, 7 and 9 decide nothing
yet. All amounts inside are whole units: money in 1/10,000, things in 1/1,000.
"""

from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field

from economy.behaviour import bank_payout, firm_payout, loan_step
from economy.ledger import (
    MONEY,
    REASONS,
    SECTORS,
    THINGS,
    Item,
    Ledger,
    LedgerError,
    NotEnough,
    average_cost,
    in_units,
    nearest,
)
from economy.settings import Settings
from economy.setup.description import Economy
from economy.setup.start import Start


class MonthStopped(RuntimeError):
    """The run cannot go on. The text says where, and whose mistake it is."""


@dataclass
class State:
    """The economy between two months."""

    economy: Economy
    settings: Settings
    ledger: Ledger
    households: int
    firms: dict[str, int]  # the firm that makes each product
    bank: int
    government: int
    month: int
    average_wage: dict[str, float]
    out_of_work: dict[str, float]
    jobs: dict[int, dict[str, float]]  # by employer and profession
    price: dict[str, float]
    tax_rates: dict[str, float]
    child_allowance: int  # of all children in a month, at the prices of the start
    expected_demand: dict[str, float]  # units
    bank_capital: int
    asset_income_last_month: int  # after tax; income of this month
    losses: dict[int, int]  # not yet set against tax
    plan: dict[str, int]
    household_buys: dict[str, int]
    government_buys: dict[str, int]

    @property
    def machine(self) -> Item:
        return "machines", self.economy.machines_are_made_of


@dataclass
class Work:
    """What is known only inside one month."""

    wages: dict[int, int] = field(default_factory=dict)
    wear: dict[int, int] = field(default_factory=dict)  # machines that wear out, and what they are worth
    wear_value: dict[int, int] = field(default_factory=dict)
    sales: dict[int, int] = field(default_factory=lambda: defaultdict(int))
    cost_of_sales: dict[int, int] = field(default_factory=lambda: defaultdict(int))
    materials_bought: dict[int, int] = field(default_factory=lambda: defaultdict(int))
    interest: dict[int, int] = field(default_factory=dict)  # received on deposits
    asset_income: int = 0  # of households, before tax


@dataclass(frozen=True)
class Month:
    """The record of one month."""

    number: int
    entries: list[tuple[int, str, int, int, int]]
    things: list[tuple[str, int, Item, int, int]]
    payments: dict[tuple[str, str, str], int]  # (reason, payer, receiver); a firm is named by its product
    flows: dict[str, dict[str, int]]  # by reason and sector
    moves: dict[str, int]  # money: how much each account moved
    things_moved: dict[str, int]
    limit: float  # what rounding can explain in one month, in units of money
    things_limit: float  # and in units of things

    @property
    def largest_move(self) -> tuple[int, str]:
        return max((abs(n), what) for what, n in self.moves.items())

    @property
    def largest_thing_moved(self) -> tuple[int, str]:
        return max((abs(n), what) for what, n in self.things_moved.items())

    @property
    def nothing_moved(self) -> bool:
        return self.largest_move[0] <= self.limit and self.largest_thing_moved[0] <= self.things_limit


def open_state(economy: Economy, settings: Settings, start: Start) -> State:
    """The start in whole units. The few units that rounding leaves are in the bank's capital."""
    products = list(economy.products)
    members = [("households", ""), *(("firms", g) for g in products), ("bank", ""), ("government", "")]
    firms = {g: i + 1 for i, g in enumerate(products)}
    bank, government = len(products) + 1, len(products) + 2

    savings = in_units(start.household_savings)
    from_assets = in_units(start.balance["deposits"]["households"] - start.household_savings)
    wallets = [savings + from_assets, *(in_units(start.firms[g]["cash"]) for g in products)]
    loans = [0, *(-in_units(start.firms[g]["loans"]) for g in products)]
    debt = in_units(start.balance["government_debt"]["bank"])
    ledger = Ledger(
        members,
        wallets=[*wallets, -sum(wallets), 0],
        loans=[*loans, -sum(loans), 0],
        debt=[0] * bank + [debt, -debt],
    )
    spare, maker = 1 + settings["spare"], economy.machines_are_made_of
    for g, firm in firms.items():
        product, made = economy.products[g], start.made[g]
        stock = settings["wanted_stock"] * made
        ledger.put("made", firm, ("stock", g), in_units(stock, THINGS), in_units(stock * start.cost[g]))
        for h, each in product.materials.items():
            amount = spare * each * made
            pieces = in_units(amount, THINGS)
            ledger.put("bought", firm, ("materials", h), pieces, in_units(amount * start.price[h]) if pieces else 0)
        amount = spare * product.machines * made
        ledger.put(
            "bought", firm, ("machines", maker), in_units(amount, THINGS), in_units(amount * start.price[maker])
        )
    ledger.begin_month()

    allowance = sum(p.necessity * p.normal.child * start.price[g] for g, p in economy.products.items())
    allowance *= settings["child_allowance"] * (1 + start.tax_rates["purchases"]) * economy.everybody.children_in_total
    professions = list(economy.professions)
    return State(
        economy=economy,
        settings=settings,
        ledger=ledger,
        households=0,
        firms=firms,
        bank=bank,
        government=government,
        month=0,
        average_wage=dict(start.average_wage),
        out_of_work={p: economy.everybody.people[p] - start.employed[p] for p in professions},
        jobs={
            **{firm: dict(start.firm_jobs[g]) for g, firm in firms.items()},
            bank: {p: float(economy.bank.jobs.get(p, 0)) for p in professions},
            government: {p: float(economy.government.jobs.get(p, 0)) for p in professions},
        },
        price=dict(start.price),
        tax_rates=dict(start.tax_rates),
        child_allowance=in_units(allowance),
        expected_demand=dict(start.made),
        bank_capital=ledger.wallets[bank] + ledger.loans[bank] + ledger.debt[bank],
        asset_income_last_month=from_assets,
        losses=dict.fromkeys([*firms.values(), bank], 0),
        plan={g: in_units(start.made[g], THINGS) for g in products},
        household_buys={g: in_units(start.uses[g]["households"], THINGS) for g in products},
        government_buys={g: in_units(start.uses[g]["government"], THINGS) for g in products},
    )


# The steps


def _nothing_yet(state: State, work: Work) -> None:
    """Held still in this sprint."""


def _produce(state: State, work: Work) -> None:
    """Step 5. Wages are part of the cost of what is made now, and are paid in step 6."""
    book = state.ledger
    for employer, jobs in state.jobs.items():
        work.wages[employer] = in_units(sum(n * state.average_wage[p] for p, n in jobs.items()))
    for g, firm in state.firms.items():
        made = state.plan[g]
        value = work.wages[firm]
        for h, each in state.economy.products[g].materials.items():
            value += book.take("used", firm, ("materials", h), _material(made, each))
        amount, worth = book.things[firm, state.machine]
        work.wear[firm] = nearest(amount * state.settings["machine_wear"])
        work.wear_value[firm] = average_cost(worth, work.wear[firm], amount)
        value += work.wear_value[firm]
        book.put("made", firm, ("stock", g), made, value)


def _money_comes_in(state: State, work: Work) -> None:
    """Step 6: wages, tax on them, help, and interest on what was there when the month began."""
    book, people, government = state.ledger, state.households, state.government
    for employer, amount in work.wages.items():
        book.pay("wages", employer, people, amount)
    book.pay("tax on wages", people, government, _share(sum(work.wages.values()), state.tax_rates["wages"]))
    lost = sum(n * state.average_wage[p] for p, n in state.out_of_work.items())
    book.pay("unemployment benefit", government, people, in_units(state.settings["unemployment_benefit"] * lost))
    book.pay("child allowance", government, people, state.child_allowance)
    wallets, _, debt = book.opening
    on_deposits = max(0.0, state.settings["base_rate"] - state.settings["deposit_spread"]) / 12
    for member in (people, *state.firms.values()):
        work.interest[member] = _share(wallets[member], on_deposits)
        book.pay("interest on deposits", state.bank, member, work.interest[member])
    work.asset_income += work.interest[people]
    on_debt = _share(debt[state.bank], state.settings["base_rate"] / 12)
    book.pay("interest on government debt", government, state.bank, on_debt)


def _shop(state: State, work: Work) -> None:
    """Step 8: households, the government, and firms for next month."""
    spent = 0
    for g, amount in state.household_buys.items():
        spent += _sell(state, work, "purchases by households", state.households, g, amount)
    state.ledger.pay(
        "tax on purchases", state.households, state.government, _share(spent, state.tax_rates["purchases"])
    )
    for g, amount in state.government_buys.items():
        _sell(state, work, "purchases by the government", state.government, g, amount)
    for g, firm in state.firms.items():
        for h, each in state.economy.products[g].materials.items():
            work.materials_bought[firm] += _sell(state, work, "materials", firm, h, _material(state.plan[g], each))
        _sell(state, work, "machines", firm, state.machine[1], work.wear[firm])


def _settle(state: State, work: Work) -> None:
    """Step 10: interest on loans, profit, tax, the loan, and what the owners receive."""
    book, chosen = state.ledger, state.settings
    machine = state.machine
    _, loans, _ = book.opening
    on_loans = (chosen["base_rate"] + chosen["loan_spread"]) / 12
    for g, firm in state.firms.items():
        interest = _share(-loans[firm], on_loans)
        book.pay("interest on loans", firm, state.bank, interest)
        profit = work.sales[firm] - work.cost_of_sales[firm] + work.interest[firm] - interest
        after_tax = profit - _tax_on_profit(state, firm, profit)
        # The normal loan follows the machines as they were before this month's purchase.
        step = nearest(loan_step(-book.loans[firm], book.opening_things[firm, machine][1],
                                 loan_share=chosen["loan_share"]))  # fmt: skip
        if step >= 0:
            book.lend(firm, step)
        else:
            book.repay(firm, min(-step, book.wallets[firm]))  # the rest waits for next month
        needed = state.expected_demand[g] * state.economy.products[g].machines * THINGS
        missing = max(0.0, needed - (book.things[firm, machine][0] - work.wear[firm]))  # those of next month
        payout = firm_payout(
            after_tax,
            book.wallets[firm],
            chosen["cash_buffer"] * (work.wages[firm] + work.materials_bought[firm]),
            payout=chosen["payout"],
            missing_share=missing / needed if needed else 0.0,
            missing_cost=missing / THINGS * state.price[machine[1]] * MONEY,
        )
        _pay_owners(state, work, firm, nearest(payout))

    # Every payment of the bank until now is income or a cost: it has not paid its tax and owners yet.
    payments = [e for e in book.entries if REASONS[e[1]].is_payment and state.bank in (e[2], e[3])]
    profit = sum(amount if to == state.bank else -amount for _, _, _, to, amount in payments)
    after_tax = profit - _tax_on_profit(state, state.bank, profit)
    payout = nearest(
        bank_payout(
            after_tax,
            state.bank_capital,
            book.loans[state.bank],
            minimum=chosen["bank_minimum"],
            target=chosen["bank_target"],
        )
    )
    _pay_owners(state, work, state.bank, payout)
    state.bank_capital += after_tax - payout

    tax = _share(work.asset_income, state.tax_rates["income_from_assets"])
    book.pay("tax on income from assets", state.households, state.government, tax)
    state.asset_income_last_month = work.asset_income - tax


def _government_borrows(state: State, work: Work) -> None:
    """Step 11: what the government is short of becomes debt, and what is left pays debt back."""
    state.ledger.government_borrows(-state.ledger.wallets[state.government])


def _time_passes(state: State, work: Work) -> None:
    """Step 12: machines wear, and the capital of the bank is compared with what it owns and owes."""
    book = state.ledger
    for firm in state.firms.values():
        book.take("worn", firm, state.machine, work.wear[firm], work.wear_value[firm])
    own = book.wallets[state.bank] + book.loans[state.bank] + book.debt[state.bank]
    if own != state.bank_capital:
        raise LedgerError(f"the bank's capital is off by {(own - state.bank_capital) / MONEY:,.4f}")


@dataclass(frozen=True)
class Step:
    number: int
    title: str
    run: Callable[[State, Work], None]


STEPS = [
    Step(1, "the change", _nothing_yet),
    Step(2, "firms look at last month", _nothing_yet),
    Step(3, "jobs and wages", _nothing_yet),
    Step(4, "firms make sure they can pay", _nothing_yet),
    Step(5, "production", _produce),
    Step(6, "money comes in", _money_comes_in),
    Step(7, "households close their gap", _nothing_yet),
    Step(8, "shopping", _shop),
    Step(9, "trade in homes and shares", _nothing_yet),
    Step(10, "firms and the bank settle", _settle),
    Step(11, "the government", _government_borrows),
    Step(12, "time passes", _time_passes),
]


def run_month(state: State) -> Month:
    """Change the state by one month, and return the record. After every step everything must balance."""
    book, work = state.ledger, Work()
    book.begin_month()
    state.month += 1
    for step in STEPS:
        book.step = step.number
        try:
            step.run(state, work)
            book.check(from_the_start=step is STEPS[-1])
        except LedgerError as error:
            whose = (
                "The program has no rule for this yet; your file is not wrong."
                if isinstance(error, NotEnough)
                else "This is a mistake in the program, not in your file."
            )
            where = f"month {state.month}, step {step.number} ({step.title})"
            raise MonthStopped(f"STOPPED in {where}: {error}. {whose}") from error
    return _record(state)


def _record(state: State) -> Month:
    book = state.ledger
    payments: dict[tuple[str, str, str], int] = defaultdict(int)
    flows: dict[str, dict[str, int]] = {}
    for _, reason, payer, receiver, amount in book.entries:
        if not REASONS[reason].is_payment:
            continue
        payments[reason, book.names[payer], book.names[receiver]] += amount
        row = flows.setdefault(reason, dict.fromkeys(SECTORS, 0))
        row[book.sectors[payer]] -= amount
        row[book.sectors[receiver]] += amount
    wallets, loans, debt = book.opening
    owners = [state.households, *state.firms.values()]
    moves = {f"money of {book.name(i)}": book.wallets[i] - wallets[i] for i in owners}
    moves |= {f"loan of {book.name(i)}": loans[i] - book.loans[i] for i in state.firms.values()}
    moves["government debt"] = debt[state.government] - book.debt[state.government]
    things = {
        f"{item[0]} of {item[1]}, {book.name(owner)}": pair[0] - book.opening_things.get((owner, item), (0, 0))[0]
        for (owner, item), pair in book.things.items()
    }
    # Each purchase is off by up to half a unit of the thing, and each payment by half a unit of money. What was made
    # is off by half a unit too, and its materials by as much as they are in one unit.
    in_recipes = sum(each for product in state.economy.products.values() for each in product.materials.values())
    purchases = sum(why == "sold" for why, *_ in book.thing_entries) + in_recipes
    limit = purchases * 0.5 / THINGS * max(state.price.values()) * MONEY + 0.5 * len(book.entries)
    things_limit = 0.5 * (1 + len(book.thing_entries) + in_recipes)
    return Month(
        state.month, book.entries, book.thing_entries, dict(payments), flows, moves, things, limit, things_limit
    )


def _sell(state: State, work: Work, reason: str, buyer: int, product: str, amount: int) -> int:
    """Goods go from the firm to the buyer, and the money the other way. Returns the money."""
    book, seller = state.ledger, state.firms[product]
    money = nearest(amount * state.price[product] * MONEY / THINGS)
    book.pay(reason, buyer, seller, money)
    work.sales[seller] += money
    work.cost_of_sales[seller] += book.take("sold", seller, ("stock", product), amount)
    if reason in ("materials", "machines"):
        book.put("bought", buyer, (reason, product), amount, money)
    return money


def _tax_on_profit(state: State, member: int, profit: int) -> int:
    """Pays it. A loss is kept, and lowers the tax of later months (REQ-44)."""
    left = profit - state.losses[member]
    state.losses[member] = max(0, -left)
    tax = _share(max(0, left), state.tax_rates["profits"])
    state.ledger.pay("tax on profits", member, state.government, tax)
    return tax


def _pay_owners(state: State, work: Work, member: int, amount: int) -> None:
    state.ledger.pay("dividends", member, state.households, amount)
    work.asset_income += amount


def _share(amount: int, rate: float) -> int:
    return nearest(amount * rate)


def _material(made: int, each: float) -> int:
    return nearest(made * each)
