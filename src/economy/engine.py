"""One month: the twelve steps of the data model, section 6, always in the same order (REQ-181).

With averages: one household for all, one firm for each product, and parts of people. Steps 1 and 9 do nothing yet.
All amounts inside are whole units: money in 1/10,000, things in 1/1,000.
"""

import math
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field

from economy import behaviour as rules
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
from economy.setup.start import HIGHEST_TAX, Start

SHARE_FILLED_SPEED = 0.2  # REQ-31
LEAST_SHARE_FILLED = 0.05
HARDSHIP = 0.05  # of the needs: REQ-25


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
    people: dict[str, float]
    average_level: float
    going_wage: dict[str, float]  # of a beginner
    average_wage: dict[str, float]
    out_of_work: dict[str, float]
    jobs: dict[int, dict[str, float]]  # by employer and profession
    public_jobs: dict[int, dict[str, float]]  # what the government and the bank want to have
    recipe: dict[str, dict[str, float]]  # beginner months for one unit
    tightness: dict[str, float]
    first_tightness: dict[str, float]
    smooth_tightness: dict[str, float]
    usual_tightness: dict[str, float]
    share_filled: dict[str, float]  # what firms count on
    filled_last_month: dict[str, float]  # what it was
    price: dict[str, float]
    first_price: dict[str, float]
    margin: dict[str, float]
    shortage_part: dict[str, float]
    tax_rates: dict[str, float]
    first_tax_rates: dict[str, float]
    debt_goal: int
    child_allowance: int  # of all children in a month, at the prices of the start
    expected_demand: dict[str, float]  # units
    demand: dict[str, float]  # last month: wanted and affordable, also what could not be delivered
    sales: dict[int, int]  # last month, in money
    bank_capital: int
    asset_income_last_month: int  # after tax; income of this month
    losses: dict[int, int]  # not yet set against tax
    # What was decided last. Each month decides again, before it is used.
    plan: dict[str, int]
    household_needs: dict[str, int]
    household_extras: dict[str, int]
    government_buys: dict[str, int]
    materials_wanted: dict[int, dict[str, int]]
    machines_wanted: dict[int, int]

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
    income: int = 0  # of households (REQ-20)
    full_needs: dict[str, int] = field(default_factory=dict)  # also what people cannot pay
    facts: dict[str, dict[str, float]] = field(default_factory=lambda: defaultdict(dict))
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
    facts: dict[str, dict[str, float]]  # what was decided and what happened, by product or profession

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
    public = {
        bank: {p: float(economy.bank.jobs.get(p, 0)) for p in professions},
        government: {p: float(economy.government.jobs.get(p, 0)) for p in professions},
    }
    plan = {g: in_units(start.made[g], THINGS) for g in products}
    needs = {
        g: in_units(p.necessity * _normal(economy, g), THINGS) for g, p in economy.products.items()
    }
    return State(
        economy=economy,
        settings=settings,
        ledger=ledger,
        households=0,
        firms=firms,
        bank=bank,
        government=government,
        month=0,
        people={p: float(economy.everybody.people[p]) for p in professions},
        average_level=start.average_level,
        going_wage={p: start.average_wage[p] / start.average_level for p in professions},
        average_wage=dict(start.average_wage),
        out_of_work={p: economy.everybody.people[p] - start.employed[p] for p in professions},
        jobs={
            **{firm: dict(start.firm_jobs[g]) for g, firm in firms.items()},
            **{who: dict(jobs) for who, jobs in public.items()},
        },
        public_jobs=public,
        recipe={
            g: {p: work * start.recipe_scale[p] for p, work in economy.products[g].work.items()} for g in products
        },
        tightness=dict(start.tightness),
        first_tightness=dict(start.tightness),
        smooth_tightness=dict(start.tightness),
        usual_tightness=dict(start.tightness),
        share_filled=dict(start.share_filled),
        filled_last_month=dict(start.share_filled),
        price=dict(start.price),
        first_price=dict(start.price),
        margin={g: economy.products[g].first_margin for g in products},
        shortage_part=dict.fromkeys(products, 0.0),
        tax_rates=dict(start.tax_rates),
        first_tax_rates=dict(start.tax_rates),
        debt_goal=debt,
        child_allowance=in_units(allowance),
        expected_demand=dict(start.made),
        demand=dict(start.made),
        sales={firm: in_units(start.made[g] * start.price[g]) for g, firm in firms.items()},
        bank_capital=ledger.wallets[bank] + ledger.loans[bank] + ledger.debt[bank],
        asset_income_last_month=from_assets,
        losses=dict.fromkeys([*firms.values(), bank], 0),
        plan=plan,
        household_needs=needs,
        household_extras={g: in_units(start.uses[g]["households"], THINGS) - needs[g] for g in products},
        government_buys={g: in_units(start.uses[g]["government"], THINGS) for g in products},
        materials_wanted={
            firm: {h: nearest(plan[g] * each) for h, each in economy.products[g].materials.items()}
            for g, firm in firms.items()
        },
        machines_wanted={
            firm: nearest(ledger.things[firm, ("machines", maker)][0] * settings["machine_wear"])
            for firm in firms.values()
        },
    )


# The steps


def _nothing_yet(state: State, work: Work) -> None:
    """Changes come in sprint 4, homes and shares in later epics."""


def _firms_look_back(state: State, work: Work) -> None:
    """Step 2. Everything is decided by what was seen last month, and by the prices of last month."""
    book, chosen, economy = state.ledger, state.settings, state.economy
    last_price = dict(state.price)
    for g, firm in state.firms.items():
        product = economy.products[g]
        state.expected_demand[g] = rules.part_of_the_way(
            state.expected_demand[g], state.demand[g], chosen["demand_speed"]
        )
        expected = state.expected_demand[g]
        stock = book.things[firm, ("stock", g)][0] / THINGS
        wanted_stock = chosen["wanted_stock"] * expected
        state.plan[g] = in_units(
            rules.planned(expected, stock, wanted_stock=wanted_stock, correction=chosen["stock_correction"]), THINGS
        )
        cost = (
            sum(amount * state.going_wage[p] for p, amount in state.recipe[g].items())
            + sum(amount * last_price[h] for h, amount in product.materials.items())
            + product.machines * (1 + chosen["spare"]) * chosen["machine_wear"] * last_price[state.machine[1]]
        )
        state.margin[g] = rules.pressed_margin(
            state.margin[g], product.first_margin, **_pick(chosen, "room", "press")
        )
        state.shortage_part[g] = rules.shortage_part(
            state.shortage_part[g], stock, wanted_stock, state.margin[g],
            **_pick(chosen, "fade", "shortage_step", "surplus_step", "lowest_margin"),
        )  # fmt: skip
        state.price[g] = cost * (1 + state.margin[g] + state.shortage_part[g])
        machines = book.things[firm, state.machine][0] / THINGS
        state.machines_wanted[firm] = in_units(
            rules.machines_to_buy(
                product.machines * expected, machines, chosen["machine_wear"] * machines,
                **_pick(chosen, "spare", "build_speed", "repair_speed", "growth_limit"),
            ),
            THINGS,
        )  # fmt: skip
        state.materials_wanted[firm] = {
            # For this month, and the spare ones, less what will be left after production.
            h: max(0, nearest(state.plan[g] * each * (1 + chosen["spare"]))
                   - max(0, book.things[firm, ("materials", h)][0] - nearest(state.plan[g] * each)))
            for h, each in product.materials.items()
        }  # fmt: skip


def _jobs_and_wages(state: State, work: Work) -> None:
    """Step 3. Pay and leaving follow the tightness of last month; then there is a new one."""
    chosen = state.settings
    for p in state.people:
        last, first = state.tightness[p], state.first_tightness[p]
        state.smooth_tightness[p] = smooth = rules.part_of_the_way(
            state.smooth_tightness[p], last, chosen["smoothing"]
        )
        change = rules.change_of_pay(
            smooth, usual=state.usual_tightness[p], at_start=first, speed=chosen["wage_speed"],
            limit=chosen["wage_limit"],
        )  # fmt: skip
        state.going_wage[p] *= 1 + change
        state.usual_tightness[p] = rules.usual_tightness(
            state.usual_tightness[p], smooth, first, **_pick(chosen, "hold", "habit")
        )
        state.share_filled[p] = max(
            LEAST_SHARE_FILLED,
            rules.part_of_the_way(state.share_filled[p], state.filled_last_month[p], SHARE_FILLED_SPEED),
        )
        leaving = rules.share_that_leaves(last, first, **_pick(chosen, "quit_rate", "quit_floor"))
        missing, dismissed, left = {}, 0.0, 0.0
        for employer, jobs in state.jobs.items():
            before = jobs[p]
            stay = before * (1 - leaving)
            needed = _people_needed(state, employer, p)
            gone = rules.dismissals(stay - needed, before, max_share=chosen["max_share"]) if stay > needed else 0.0
            jobs[p] = stay - gone
            missing[employer] = max(0.0, needed - stay)
            left += before - stay
            dismissed += gone
        looking = state.people[p] - sum(jobs[p] for jobs in state.jobs.values())
        advertised = {
            k: rules.adverts(n, state.share_filled[p], cap=chosen["advert_cap"]) for k, n in missing.items()
        }
        together = sum(advertised.values())
        if together > 0:
            state.filled_last_month[p] = rules.applicants_found(together, looking, chosen["match_chance"]) / together
        hired = 0.0
        for employer, number in advertised.items():
            new = min(missing[employer], number * state.filled_last_month[p])
            state.jobs[employer][p] += new
            hired += new
        if together + looking > 0:
            state.tightness[p] = together / (together + looking)
        work.facts["leave"][p], work.facts["dismissed"][p], work.facts["hired"][p] = left, dismissed, hired
    employed = {p: sum(jobs[p] for jobs in state.jobs.values()) for p in state.people}
    floor = chosen["wage_floor"] * sum(state.going_wage[p] * n for p, n in employed.items())
    floor /= sum(employed.values()) or 1  # when nobody works there is no average
    for p, n in employed.items():
        state.going_wage[p] = max(floor, state.going_wage[p])
        state.average_wage[p] = state.going_wage[p] * state.average_level
        state.out_of_work[p] = state.people[p] - n


def _people_needed(state: State, employer: int, profession: str) -> float:
    """REQ-30: for what is planned, as far as the machines allow it."""
    if employer in state.public_jobs:
        return state.public_jobs[employer][profession]
    g = state.ledger.names[employer]
    amount = min(state.plan[g], _allowed(state, employer, state.machine, state.economy.products[g].machines))
    return amount / THINGS * state.recipe[g].get(profession, 0.0) / state.average_level


def _firms_can_pay(state: State, work: Work) -> None:
    """Step 4. First a loan. If that is not enough: fewer machines, then fewer materials, then fewer people."""
    book = state.ledger
    for g, firm in state.firms.items():
        wages = _wages_of(state, firm)
        materials = {h: _cost(state, h, n) for h, n in state.materials_wanted[firm].items()}
        machines = _cost(state, state.machine[1], state.machines_wanted[firm])
        cash = book.wallets[firm]
        wanted = wages + sum(materials.values()) + machines - cash
        loan = _loan_allowed(state, firm, wanted, book.things[firm, state.machine][1])
        if loan:
            book.lend(firm, loan)
        work.facts["borrowed"][g] = loan / MONEY
        left = cash + loan
        if left < wages + sum(materials.values()) + machines:
            _spend_less(state, work, firm, left, wages, sum(materials.values()))


def _loan_allowed(state: State, firm: int, wanted: float, machines: int) -> int:
    """REQ-50, for a loan of step 4 and for the normal loan of step 10."""
    book, chosen = state.ledger, state.settings
    return math.floor(
        rules.new_loan(
            wanted, loan=-book.loans[firm], normal=chosen["loan_share"] * machines, sales=state.sales[firm],
            capital=state.bank_capital, all_loans=book.loans[state.bank], minimum=chosen["bank_minimum"],
            service_limit=chosen["debt_service_limit"], rate=(chosen["base_rate"] + chosen["loan_spread"]) / 12,
        )
    )  # fmt: skip


def _spend_less(state: State, work: Work, firm: int, left: int, wages: int, materials: int) -> None:
    """REQ-46: who cannot be paid is dismissed before working, and what cannot be paid is not ordered."""
    if left < wages:
        share = left / wages * (1 - 1e-9)  # a little less, so that rounding never asks for more than there is
        for p, n in state.jobs[firm].items():
            state.jobs[firm][p] = n * share
            state.out_of_work[p] += n * (1 - share)
            work.facts["dismissed"][p] = work.facts["dismissed"].get(p, 0.0) + n * (1 - share)
        wages = _wages_of(state, firm)
    left = max(0, left - wages)
    if left < materials:
        state.materials_wanted[firm] = {
            h: math.floor(n * left / materials) for h, n in state.materials_wanted[firm].items()
        }
        materials = sum(_cost(state, h, n) for h, n in state.materials_wanted[firm].items())
    left = max(0, left - materials)
    price = state.price[state.machine[1]] * MONEY / THINGS
    state.machines_wanted[firm] = min(state.machines_wanted[firm], math.floor(left / price))


def _produce(state: State, work: Work) -> None:
    """Step 5. Wages are part of the cost of what is made now, and are paid in step 6."""
    book = state.ledger
    for employer in state.jobs:
        work.wages[employer] = _wages_of(state, employer)
    for g, firm in state.firms.items():
        product = state.economy.products[g]
        made = min(state.plan[g], _allowed(state, firm, state.machine, product.machines))
        for p, each in state.recipe[g].items():
            if each > 0:
                made = min(made, in_units(state.jobs[firm][p] * state.average_level / each, THINGS))
        for h, each in product.materials.items():
            made = min(made, _allowed(state, firm, ("materials", h), each))
        value = work.wages[firm]
        for h, each in product.materials.items():
            value += book.take("used", firm, ("materials", h), _material(made, each))
        amount, worth = book.things[firm, state.machine]
        work.wear[firm] = nearest(amount * state.settings["machine_wear"])
        work.wear_value[firm] = average_cost(worth, work.wear[firm], amount)
        value += work.wear_value[firm]
        book.put("made", firm, ("stock", g), made, value)
        work.facts["planned"][g], work.facts["made"][g] = state.plan[g] / THINGS, made / THINGS


def _allowed(state: State, firm: int, item: Item, each: float) -> int:
    """How much can be made with the machines or the material in hand. Less than one piece missing is not missing."""
    there = state.ledger.things[firm, item][0]
    planned = state.plan[state.ledger.names[firm]]
    if nearest(planned * each) <= there:
        return planned
    return math.floor(there / each)


def _money_comes_in(state: State, work: Work) -> None:
    """Step 6: wages, tax on them, help, and interest on what was there when the month began."""
    book, people, government = state.ledger, state.households, state.government
    for employer, amount in work.wages.items():
        book.pay("wages", employer, people, amount)
    book.pay("tax on wages", people, government, _share(sum(work.wages.values()), state.tax_rates["wages"]))
    lost = sum(n * state.average_wage[p] for p, n in state.out_of_work.items())
    book.pay("unemployment benefit", government, people, in_units(state.settings["unemployment_benefit"] * lost))
    book.pay("child allowance", government, people, state.child_allowance)
    work.income = state.asset_income_last_month + sum(
        amount if to == people else -amount for _, _, by, to, amount in book.entries if people in (by, to)
    )
    needs = _needs(state)
    support = nearest(
        rules.income_support(work.income, sum(needs.values()), line=state.settings["income_support_line"])
    )
    if support:
        book.pay("income support", government, people, support)
        work.income += support
    wallets, _, debt = book.opening
    on_deposits = max(0.0, state.settings["base_rate"] - state.settings["deposit_spread"]) / 12
    for member in (people, *state.firms.values()):
        work.interest[member] = _share(wallets[member], on_deposits)
        book.pay("interest on deposits", state.bank, member, work.interest[member])
    work.asset_income += work.interest[people]
    on_debt = _share(debt[state.bank], state.settings["base_rate"] / 12)
    book.pay("interest on government debt", government, state.bank, on_debt)


def _households_decide(state: State, work: Work) -> None:
    """Step 7, for the core: extras are cut first, then savings are used, and then needs are cut (REQ-21 to 26)."""
    book, chosen, products = state.ledger, state.settings, state.economy.products
    names, with_tax = list(products), 1 + state.tax_rates["purchases"]
    costs = _needs(state)
    needs = sum(costs.values())
    savings = book.opening[0][state.households] - state.asset_income_last_month
    work.full_needs = {g: in_units(p.necessity * _normal(state.economy, g), THINGS) for g, p in products.items()}
    shares = rules.affordable_needs(
        [costs[g] for g in names], [products[g].necessity for g in names], work.income + savings
    )
    for g, share in zip(names, shares, strict=True):
        full = work.full_needs[g]
        state.household_needs[g] = full if share == 1 else math.floor(full * share)
    extras = rules.extras_when_savings_follow_surplus(
        work.income, needs, savings,
        tendency=state.economy.everybody.tendency_to_spend.average, use_of_savings=chosen["use_of_savings"],
    )  # fmt: skip
    mix = rules.mix_of_extras(
        [(1 - products[g].necessity) * _normal(state.economy, g) for g in names],
        [state.price[g] for g in names],
        [state.first_price[g] for g in names],
        [products[g].reaction_to_price for g in names],
    )
    one = sum(n * state.price[g] for n, g in zip(mix, names, strict=True)) * with_tax * MONEY
    for n, g in zip(mix, names, strict=True):
        together = in_units(work.full_needs[g] / THINGS + n * extras / one, THINGS)
        state.household_extras[g] = together - work.full_needs[g]


def _shop(state: State, work: Work) -> None:
    """Step 8: households, the government, and firms for next month."""
    people, maker = state.households, state.machine[1]
    given_needs, given_extras, given_public = {}, {}, {}
    given: dict[int, dict[tuple[str, str], int]] = {firm: {} for firm in state.firms.values()}
    for g, seller in state.firms.items():
        buyers = [(firm, "materials") for firm in given if g in state.materials_wanted[firm]]
        buyers += [(firm, "machines") for firm in given if g == maker]
        wanted = [state.materials_wanted[f][g] if what == "materials" else state.machines_wanted[f]
                  for f, what in buyers]  # fmt: skip
        there = state.ledger.things[seller, ("stock", g)][0]
        others = [state.household_extras[g], state.government_buys[g], *wanted]
        given_needs[g], (given_extras[g], given_public[g], *rest) = rules.share_out(
            there, state.household_needs[g], others
        )
        for (firm, what), amount in zip(buyers, rest, strict=True):
            given[firm][what, g] = amount
        state.demand[g] = (state.household_needs[g] + sum(others)) / THINGS
        work.facts["wanted"][g] = state.demand[g]
        work.facts["sold"][g] = (given_needs[g] + given_extras[g] + given_public[g] + sum(rest)) / THINGS

    spent = sum(
        _sell(state, work, "purchases by households", people, g, given_needs[g] + given_extras[g]) for g in state.firms
    )
    state.ledger.pay("tax on purchases", people, state.government, _share(spent, state.tax_rates["purchases"]))
    for g, amount in given_public.items():
        _sell(state, work, "purchases by the government", state.government, g, amount)
    for firm, purchases in given.items():
        for (what, h), amount in purchases.items():
            money = _sell(state, work, what, firm, h, amount)
            if what == "materials":
                work.materials_bought[firm] += money
    state.sales = {firm: work.sales[firm] for firm in state.firms.values()}
    if full := sum(n * state.price[g] for g, n in work.full_needs.items()):
        missing = 1 - sum(n * state.price[g] for g, n in given_needs.items()) / full
        missing = max(0.0, missing)
        work.facts["needs"] = {"missing": missing, "hardship": float(missing > HARDSHIP)}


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
        step = nearest(rules.loan_step(-book.loans[firm], book.opening_things[firm, machine][1],
                                 loan_share=chosen["loan_share"]))  # fmt: skip
        if step >= 0:
            book.lend(firm, _loan_allowed(state, firm, step, book.opening_things[firm, machine][1]))
        else:
            book.repay(firm, min(-step, book.wallets[firm]))  # the rest waits for next month
        needed = state.expected_demand[g] * state.economy.products[g].machines * THINGS
        missing = needed - (book.things[firm, machine][0] - work.wear[firm])  # those of next month
        if missing < 1:  # less than one piece is not missing
            missing = 0.0
        payout = rules.firm_payout(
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
        rules.bank_payout(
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
    """What the government is short of becomes debt, and what is left pays debt back."""
    state.ledger.government_borrows(-state.ledger.wallets[state.government])


def _government_looks_at_its_debt(state: State, work: Work) -> None:
    """Step 11. The new tax rates hold from next month."""
    _government_borrows(state, work)
    for name, rate in state.tax_rates.items():
        state.tax_rates[name] = rules.next_tax_rate(
            rate, state.first_tax_rates[name], debt=state.ledger.debt[state.bank], goal=state.debt_goal,
            strength=state.settings["debt_strength"], speed=state.settings["tax_speed"], highest=HIGHEST_TAX,
        )  # fmt: skip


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
    Step(2, "firms look at last month", _firms_look_back),
    Step(3, "jobs and wages", _jobs_and_wages),
    Step(4, "firms make sure they can pay", _firms_can_pay),
    Step(5, "production", _produce),
    Step(6, "money comes in", _money_comes_in),
    Step(7, "households close their gap", _households_decide),
    Step(8, "shopping", _shop),
    Step(9, "trade in homes and shares", _nothing_yet),
    Step(10, "firms and the bank settle", _settle),
    Step(11, "the government", _government_looks_at_its_debt),
    Step(12, "time passes", _time_passes),
]


def run_month(state: State, steps: list[Step] | None = None) -> Month:
    """Change the state by one month, and return the record. After every step everything must balance."""
    book, work = state.ledger, Work()
    book.begin_month()
    state.month += 1
    steps = steps or STEPS
    for step in steps:
        book.step = step.number
        try:
            step.run(state, work)
            book.check(from_the_start=step is steps[-1])
        except LedgerError as error:
            whose = (
                "The program has no rule for this yet; your file is not wrong."
                if isinstance(error, NotEnough)
                else "This is a mistake in the program, not in your file."
            )
            where = f"month {state.month}, step {step.number} ({step.title})"
            raise MonthStopped(f"STOPPED in {where}: {error}. {whose}") from error
    return _record(state, work)


def _record(state: State, work: Work) -> Month:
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
    for p, n in state.out_of_work.items():
        work.facts["out of work"][p] = n
        work.facts["pay"][p] = state.going_wage[p]
    for g, firm in state.firms.items():
        work.facts["price"][g] = state.price[g]
        work.facts["in stock"][g] = book.things[firm, ("stock", g)][0] / THINGS
    # Each purchase is off by up to half a unit of the thing, and each payment by half a unit of money. What was made
    # is off by half a unit too. Its materials follow it twice: what is used, and what is bought with the spare ones.
    twice = 2 + state.settings["spare"]
    recipes = [(h, each * twice) for p in state.economy.products.values() for h, each in p.materials.items()]
    in_recipes = sum(each for _, each in recipes)
    purchases = sum(why == "sold" for why, *_ in book.thing_entries)
    in_money = purchases * max(state.price.values()) + sum(each * state.price[h] for h, each in recipes)
    limit = 0.5 / THINGS * in_money * MONEY + 0.5 * len(book.entries)
    things_limit = 0.5 * (1 + len(book.thing_entries) + in_recipes)
    return Month(
        state.month, book.entries, book.thing_entries, dict(payments), flows, moves, things, limit, things_limit,
        dict(work.facts),
    )


def _pick(settings: Settings, *names: str) -> dict[str, float]:
    return {name: settings[name] for name in names}


def _normal(economy: Economy, product: str) -> float:
    """What all people together buy of it in a normal month."""
    normal, group = economy.products[product].normal, economy.everybody
    return normal.adult * sum(group.people.values()) + normal.child * group.children_in_total


def _needs(state: State) -> dict[str, float]:
    """What the needs of all people cost now, with the tax on purchases, in units of money."""
    with_tax = (1 + state.tax_rates["purchases"]) * MONEY
    return {
        g: p.necessity * _normal(state.economy, g) * state.price[g] * with_tax
        for g, p in state.economy.products.items()
    }


def _wages_of(state: State, employer: int) -> int:
    return in_units(sum(n * state.average_wage[p] for p, n in state.jobs[employer].items()))


def _cost(state: State, product: str, amount: int) -> int:
    return nearest(amount * state.price[product] * MONEY / THINGS)


def _sell(state: State, work: Work, reason: str, buyer: int, product: str, amount: int) -> int:
    """Goods go from the firm to the buyer, and the money the other way. Returns the money."""
    book, seller = state.ledger, state.firms[product]
    money = _cost(state, product, amount)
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
