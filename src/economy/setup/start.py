"""The start of an economy, calculated so that nothing moves (data model, 5a, steps 1 to 8; REQ-13).

With averages: all households are one average household, and parts of people are allowed.
"""

import math
from dataclasses import dataclass

import numpy as np

from economy.behaviour import SPARE_PAID, extras_when_savings_follow_surplus
from economy.ledger import THINGS
from economy.settings import Settings
from economy.setup.description import Economy

AVERAGE_LEVEL = 1.5  # experience is spread evenly, from a beginner (1) to the end of working life (2): REQ-38
HIGHEST_TAX = 0.7  # REQ-54
SMALLEST_PRICE = 1e-9  # as a part of the highest price; below it a price is 0 and the rest is rounding
ROUNDING = 1e-9
LARGEST_ROUNDING = 1e-4  # of the income of all households: what rounding one purchase may cost
CLOSE_ENOUGH = 1e-12  # largest relative change in the last round
MOST_ROUNDS = 1000
HIGHEST_ON_THE_WAY = 0.95  # a tax rate while the start is searched for; what ends above HIGHEST_TAX is refused

ByProfession = dict[str, float]
ByProduct = dict[str, float]


class StartRefused(ValueError):
    """This description has no start in which nothing moves."""


@dataclass(frozen=True)
class Start:
    employed: ByProfession
    average_level: float
    average_wage: ByProfession
    recipe_scale: ByProfession
    tax_scale: float
    tax_rates: dict[str, float]
    made: ByProduct
    cost: ByProduct
    price: ByProduct
    firm_jobs: dict[str, ByProfession]
    uses: dict[str, dict[str, float]]
    leavers: ByProfession
    looking: ByProfession
    advertised: ByProfession
    tightness: ByProfession
    share_filled: ByProfession
    household_income: float
    household_needs: float
    household_extras: float
    household_savings: float  # without last month's income from assets, which also lies in the wallet
    balance: dict[str, dict[str, float]]  # what is owned (+) and owed (-), by sector
    firms: dict[str, dict[str, float]]  # by product: cash, loans, profit before tax, machines, stock and materials
    bank_capital: float
    real_things: dict[str, float]


def calculate_start(economy: Economy, settings: Settings) -> Start:
    professions, products = list(economy.professions), list(economy.products)
    group, government = economy.everybody, economy.government

    def by_profession(table: dict) -> np.ndarray:
        return np.array([float(table.get(p, 0)) for p in professions])

    def by_product(read) -> np.ndarray:
        return np.array([float(read(economy.products[g])) for g in products])

    people = by_profession(group.people)
    going_wage = np.array([economy.professions[p].beginner_wage for p in professions])
    wage = going_wage * AVERAGE_LEVEL
    work = np.array([by_profession(economy.products[g].work) for g in products])  # product x profession
    materials = np.array([[economy.products[g].materials.get(h, 0.0) for h in products] for g in products])
    machines = by_product(lambda g: g.machines) * (1 + settings["spare"])
    wear = machines * settings["machine_wear"]
    margin = by_product(lambda g: g.first_margin)
    necessity = by_product(lambda g: g.necessity)
    child_normal = by_product(lambda g: g.normal.child)
    normal = by_product(lambda g: g.normal.adult) * people.sum() + child_normal * group.children_in_total
    government_buys = np.array([float(government.buys.get(g, 0)) for g in products])
    maker = products.index(economy.machines_are_made_of)

    # Step 1: the work that is left for firms.
    employed = people * (1 - economy.start_unemployment)
    public_jobs, bank_jobs = by_profession(government.jobs), by_profession(economy.bank.jobs)
    firm_people = employed - public_jobs - bank_jobs
    available = firm_people * AVERAGE_LEVEL
    for i, p in enumerate(professions):
        if firm_people[i] <= 0:
            raise StartRefused(
                f"profession {p}: the government and the bank employ {public_jobs[i] + bank_jobs[i]:g} people, and "
                f"only {employed[i]:g} have a job. Nobody is left for firms"
            )
        if not work[:, i].any():
            raise StartRefused(f"profession {p}: no product needs its work, so its people cannot have jobs")

    # What one unit needs of each product: materials, and machines that replace worn ones.
    inputs = materials.copy()
    inputs[:, maker] += wear
    unit = np.eye(len(products))

    def prices(recipe_scale: np.ndarray) -> np.ndarray:
        """Step 2: all prices together, because products need each other."""
        markup = np.diag(1 + margin)
        return np.linalg.solve(unit - markup @ inputs, markup @ (work @ (recipe_scale * going_wage)))

    def quantities(bought: np.ndarray) -> np.ndarray:
        """Step 4: what has to be made when this is bought by households and the government."""
        return np.linalg.solve(unit - inputs.T, bought)

    _check_it_can_be_made(professions, prices, quantities, work, available, necessity * normal,
                          (1 - necessity) * normal, government_buys)  # fmt: skip

    base = settings["base_rate"]
    on_debt = base / 12
    on_loans = (base + settings["loan_spread"]) / 12
    on_deposits = max(0.0, base - settings["deposit_spread"]) / 12
    user_rates = government.taxes.model_dump()
    if not any(user_rates.values()):
        raise StartRefused("the tax rates bring in nothing, so the government cannot pay what it spends")
    _check_that_pay_and_margins_rest(economy, settings, going_wage, employed)
    highest_scale = HIGHEST_ON_THE_WAY / max(user_rates.values())
    benefit = settings["unemployment_benefit"] * float(wage @ (people - employed))
    all_wages, public_wages, bank_wages = (float(wage @ jobs) for jobs in (employed, public_jobs, bank_jobs))
    tendency, use_of_savings = group.tendency_to_spend.average, settings["use_of_savings"]

    recipe_scale, tax_scale, from_assets = np.ones(len(professions)), 1.0, 0.0
    before = None
    for _ in range(MOST_ROUNDS):
        rates = {name: rate * tax_scale for name, rate in user_rates.items()}
        with_tax = 1 + rates["purchases"]
        price = prices(recipe_scale)
        cost = price / (1 + margin)

        # Step 3: income and spending of the average household. Step 6: its savings rest when all surplus is spent.
        allowance = settings["child_allowance"] * float(necessity * child_normal @ price) * with_tax
        allowance *= group.children_in_total
        needs = float(necessity * normal @ price) * with_tax
        income = all_wages * (1 - rates["wages"]) + benefit + allowance + from_assets
        surplus = income - needs
        savings = (1 - tendency) * surplus / use_of_savings
        extras = (
            extras_when_savings_follow_surplus(income, needs, savings, tendency=tendency, use_of_savings=use_of_savings)
            if surplus > 0
            else surplus
        )
        optional = (1 - necessity) * normal
        bought = necessity * normal + optional * extras / (float(optional @ price) * with_tax)
        made = quantities(bought + government_buys)  # step 4

        # Step 5: only the mix of professions in the recipes, so the scales are 1 on average, weighted by work.
        needed = made @ work
        ratio = available / needed
        new_scale = ratio * needed.sum() / available.sum()

        # Step 6: firms, the bank, and what the government owes.
        # One firm for each product, so all of this is a row with a number for each firm.
        machine_value = machines * made * price[maker]
        firm_loans = settings["loan_share"] * machine_value
        firm_costs = made * (work @ (recipe_scale * going_wage) + materials @ price)
        buffer = settings["cash_buffer"] * firm_costs
        kept = ((1 - settings["payout"]) / SPARE_PAID - 1) * (1 - rates["profits"])
        margin_earned = (price - cost) * made
        firm_profits = (margin_earned - on_loans * firm_loans + on_deposits * buffer) / (1 - on_deposits * kept)
        firm_cash = buffer + kept * firm_profits
        loans, firm_profit, cash = float(firm_loans.sum()), float(firm_profits.sum()), float(firm_cash.sum())
        bank_capital = (settings["bank_minimum"] + settings["bank_target"]) * loans
        deposits = savings + from_assets
        debt = deposits + cash + bank_capital - loans
        bank_profit = on_loans * loans + on_debt * debt - on_deposits * (deposits + cash) - bank_wages
        dividends = (firm_profit + bank_profit) * (1 - rates["profits"])
        asset_income = dividends + on_deposits * deposits
        new_from_assets = asset_income * (1 - rates["income_from_assets"])

        # Step 7: one number for all tax rates, so that the government receives what it pays.
        paid = public_wages + benefit + allowance + float(government_buys @ price) + on_debt * debt
        taxed = {
            "wages": all_wages,
            "profits": firm_profit + bank_profit,
            "purchases": float(bought @ price),
            "income_from_assets": asset_income,
        }
        received = sum(user_rates[name] * amount for name, amount in taxed.items())
        new_tax_scale = min(paid / received, highest_scale) if received > 0 else highest_scale

        now = np.array([*new_scale, new_tax_scale, new_from_assets, *made, *price, debt])
        if not np.isfinite(now).all():
            break
        recipe_scale, tax_scale, from_assets = new_scale, new_tax_scale, new_from_assets
        if before is not None and np.all(np.abs(now - before) <= CLOSE_ENOUGH * np.maximum(np.abs(now), 1e-9)):
            break
        before = now
    else:
        raise StartRefused(
            f"the search for a start did not settle in {MOST_ROUNDS} rounds. This does not prove that there is none"
        )

    if not np.isfinite(now).all():
        raise StartRefused("no start was found: the numbers grow without end")
    for g, profit, left in zip(products, firm_profits, firm_cash, strict=True):
        if profit < 0:
            raise StartRefused(
                f"the firm that makes {g} would lose {-profit:,.1f} every month: its margin does not pay the interest "
                "on its loans. A higher first_margin would help"
            )
        if left < 0:
            raise StartRefused(f"the firm that makes {g} would have no cash left after paying its owners")
    if problem := _tax_problem(rates):  # after the firms: a firm without cash can also push the taxes up
        raise StartRefused(problem)
    if bank_profit < 0:
        raise StartRefused(
            f"the bank would lose {-bank_profit:,.1f} every month: the interest it earns does not pay its people. "
            "Fewer jobs in the bank would help"
        )
    if income < settings["income_support_line"] * needs:
        raise StartRefused(
            f"the average household has {income / needs:.2f} times what it needs, which is below income_support_line, "
            "so everybody would receive income support"
        )
    if debt <= 0:
        raise StartRefused(
            f"the government would have no debt ({debt:,.0f}), because people save too little. The rule for taxes "
            "needs a debt above 0. A lower tendency_to_spend gives more savings, and may help"
        )

    # Last, because it is the smallest problem: such a start exists, but the first month moves it (REQ-50).
    for g, has, costs, new in zip(products, firm_cash, firm_costs, wear * made * price[maker], strict=True):
        if has < (costs + new) * (1 - ROUNDING):
            raise StartRefused(
                f"With payout {settings['payout']:g}, cash_buffer {settings['cash_buffer']:g} and first_margin "
                f"{100 * economy.products[g].first_margin:g}%, the firm that makes {g} keeps {has:,.0f} in cash "
                "and needs "
                f"{costs + new:,.0f} for a month of wages, materials and machines. It would borrow every month. "
                "Raise cash_buffer first, in the settings. A lower payout or a higher first_margin may also be enough"
            )
    # Things are counted in 1/1,000. If that is worth much, rounding is seen in the results.
    dearest = int(np.argmax(price))
    if price[dearest] / THINGS / 2 > LARGEST_ROUNDING * income:
        raise StartRefused(
            f"product {products[dearest]}: one unit costs {price[dearest]:,.0f}, and all households together have an "
            f"income of {income:,.0f} a month. The program counts in 1/{THINGS:,} of a unit, and that is too coarse "
            "here. Describe the product in smaller units"
        )

    firm_jobs = made[:, None] * work * recipe_scale / AVERAGE_LEVEL
    openings = [_openings(p, people[i], employed[i], settings) for i, p in enumerate(professions)]

    def named(values) -> ByProfession:
        return dict(zip(professions, map(float, values), strict=True))

    def named_products(values) -> ByProduct:
        return dict(zip(products, map(float, values), strict=True))

    materials_used, worn = made @ materials, float(wear @ made)
    stock = settings["wanted_stock"] * made * cost
    in_hand = (1 + settings["spare"]) * made * (materials @ price)
    return Start(
        employed=named(employed),
        average_level=AVERAGE_LEVEL,
        average_wage=named(wage),
        recipe_scale=named(recipe_scale),
        tax_scale=float(tax_scale),
        tax_rates=rates,
        made=named_products(made),
        cost=named_products(cost),
        price=named_products(price),
        firm_jobs={g: named(firm_jobs[i]) for i, g in enumerate(products)},
        uses={
            g: {
                "households": float(bought[i]),
                "materials": float(materials_used[i]),
                "machines": worn if i == maker else 0.0,
                "government": float(government_buys[i]),
            }
            for i, g in enumerate(products)
        },
        leavers=named(o[0] for o in openings),
        looking=named(o[1] for o in openings),
        advertised=named(o[2] for o in openings),
        tightness=named(o[2] / (o[2] + o[1]) for o in openings),
        share_filled=named(o[0] / o[2] for o in openings),
        household_income=income,
        household_needs=needs,
        household_extras=extras,
        household_savings=savings,
        balance={
            "deposits": {"households": deposits, "firms": cash, "bank": -(deposits + cash), "government": 0.0},
            "loans": {"households": 0.0, "firms": -loans, "bank": loans, "government": 0.0},
            "government_debt": {"households": 0.0, "firms": 0.0, "bank": debt, "government": -debt},
        },
        firms={
            g: {
                "cash": float(firm_cash[i]),
                "loans": float(firm_loans[i]),
                "profit": float(firm_profits[i]),
                "machines": float(machine_value[i]),
                "goods in stock": float(stock[i]),
                "materials in hand": float(in_hand[i]),
            }
            for i, g in enumerate(products)
        },
        bank_capital=bank_capital,
        real_things={
            "machines": float(machine_value.sum()),
            "goods in stock": float(stock.sum()),
            "materials in hand": float(in_hand.sum()),
        },
    )


def _check_it_can_be_made(professions, prices, quantities, work, available, needs, optional, government_buys) -> None:
    """Refuse at once, with the reason, what no number of rounds could solve."""
    try:
        first_prices = prices(np.ones(work.shape[1]))
    except np.linalg.LinAlgError:
        first_prices = np.array([-1.0])
    if not (first_prices > SMALLEST_PRICE * first_prices.max()).all():
        raise StartRefused(
            "no positive price exists: making one unit uses up more than one unit of materials and machines, or a "
            "product needs no work at all. Look at machines and materials"
        )
    if not optional.any():
        raise StartRefused(
            "people have nothing to buy beyond their needs: every product has a necessity of 1 or a normal amount of 0"
        )
    for p, amount in zip(professions, quantities(needs + optional + government_buys) @ work, strict=True):
        if amount <= 0:
            raise StartRefused(f"profession {p}: nobody buys the products that need its work")
    work_left = available.sum() - quantities(needs + government_buys) @ work.sum(axis=1)
    if work_left <= 0:
        raise StartRefused(
            f"the needs of people and the purchases of the government take more work than there is: "
            f"{available.sum() - work_left:,.0f} beginner months, and firms have {available.sum():,.0f}. "
            "Fewer children, smaller purchases, or less work, fewer machines or materials for one unit would help"
        )


def _check_that_pay_and_margins_rest(economy: Economy, settings: Settings, going_wage, employed) -> None:
    """Refuse what the rules for prices and pay would move in the first month."""
    for g, product in economy.products.items():
        if product.first_margin < settings["lowest_margin"]:
            raise StartRefused(
                f"product {g}: first_margin {product.first_margin:g} is below lowest_margin, "
                f"{settings['lowest_margin']:g}, so its price would rise at once. "
                "Raise first_margin, or lower lowest_margin in the settings"
            )
    part, together = settings["wage_floor"], float(employed.sum())
    floor = part * float(going_wage @ employed) / together
    for p, pay, people in zip(economy.professions, going_wage, employed, strict=True):
        if pay < floor:
            others = float(going_wage @ employed) - pay * people
            enough = math.ceil(100 * part * others / (together - part * people) - ROUNDING) / 100
            raise StartRefused(
                f"profession {p}: the pay of a beginner, {pay:.2f}, is below wage_floor, which is "
                f"{settings['wage_floor']:g} of the average and comes to {floor:.2f}, so it would rise at once. "
                f"Raise it to at least {enough:.2f}, "
                "because the average rises with it, or lower wage_floor in the settings"
            )


def _tax_problem(rates: dict[str, float]) -> str | None:
    name, rate = max(rates.items(), key=lambda item: item[1])
    if rate <= HIGHEST_TAX:
        return None
    return f"the tax on {name} would have to be above {HIGHEST_TAX:.0%}, the limit, to pay for what the government does"


def _openings(profession: str, people: float, employed: float, settings: Settings) -> tuple[float, float, float]:
    """Step 8: who leaves, who is looking when people apply, and how many jobs are advertised."""
    leavers = settings["quit_rate"] * employed
    looking = people - employed + leavers
    adverts = adverts_needed(leavers, looking, settings["match_chance"])
    if adverts > settings["advert_cap"] * leavers:
        raise StartRefused(
            f"profession {profession}: firms would have to advertise {adverts / leavers:.1f} jobs for each person who "
            f"leaves, and advert_cap allows {settings['advert_cap']:g}"
        )
    return leavers, looking, adverts


def adverts_needed(leavers: float, looking: float, match_chance: float) -> float:
    """How many jobs must be advertised so that as many people are hired as leave."""
    if leavers >= match_chance * looking:
        raise StartRefused(f"{leavers:g} people leave each month, and at most {match_chance * looking:g} can be hired")

    def hired(adverts: float) -> float:
        return adverts * -math.expm1(-match_chance * looking / adverts)

    low = high = leavers
    while hired(high) < leavers:
        high *= 2
    for _ in range(100):
        middle = (low + high) / 2
        low, high = (middle, high) if hired(middle) < leavers else (low, middle)
    return high
