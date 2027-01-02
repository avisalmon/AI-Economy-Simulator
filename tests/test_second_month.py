"""Months away from rest, against a second program that somebody else wrote from the text (REQ-181 to 185).

Everything is pushed by a few percent, each number by another amount, and then every payment, price, job and stock is
compared. A month at rest would prove little: many broken programs give the same quiet month.
"""

import random

import pytest

import second_month
from economy.engine import open_state, run_month
from economy.ledger import MONEY, THINGS
from economy.settings import Settings
from economy.setup.description import economy_from_dict
from economy.setup.start import calculate_start
from worlds import CORE, THREE, UNEQUAL, UNEQUAL_PURCHASES, UNEQUAL_SETTINGS

OTHER_RULES = {
    "habit": 30, "hold": 0.2, "match_chance": 0.6, "wage_speed": 0.05, "smoothing": 0.3, "wage_limit": 0.002,
    "quit_rate": 0.012, "quit_floor": 0.7, "advert_cap": 2, "max_share": 0.03, "room": 0.02, "press": 0.04,
    "lowest_margin": 0.05, "shortage_step": 0.012, "surplus_step": 0.003, "fade": 8, "demand_speed": 0.2,
    "stock_correction": 0.5, "growth_limit": 0.006, "build_speed": 0.01, "repair_speed": 0.05, "debt_strength": 1.5,
    "tax_speed": 0.2, "cash_buffer": 1.3, "payout": 0.6, "use_of_savings": 0.04,
}  # fmt: skip
CASES = {
    "core": (CORE, {}),
    "unequal": (UNEQUAL, UNEQUAL_SETTINGS),
    "purchases": (UNEQUAL_PURCHASES, {}),
    "three": (THREE, {}),
    "other settings": (THREE, OTHER_RULES),
}
NAMES = {
    "tax wages": "tax on wages", "benefit": "unemployment benefit", "allowance": "child allowance",
    "int dep": "interest on deposits", "int gov": "interest on government debt", "int loans": "interest on loans",
    "purchases hh": "purchases by households", "tax purchases": "tax on purchases", "tax profits": "tax on profits",
    "purchases gov": "purchases by the government", "tax assets": "tax on income from assets",
}  # fmt: skip


def pushed_pair(world, chosen, seed, size):
    """The same economy in both programs, with the same pushes."""
    economy, settings = economy_from_dict(world), Settings(chosen)
    start = calculate_start(economy, settings)
    ours, other = open_state(economy, settings, start), second_month.init(economy, settings, start)
    luck, book = random.Random(seed), ours.ledger

    def push():
        return 1 + luck.uniform(-size, size)

    def both(pairs, names, highest=float("inf")):
        for mine, theirs in pairs:
            for name in names:
                mine[name] = theirs[name] = min(highest, mine[name] * push())

    both([(ours.price, other.price), (ours.margin, other.margin)], ours.firms)
    both([(ours.expected_demand, other.exp), (ours.demand, other.dem)], ours.firms)
    both([(ours.going_wage, other.going)], ours.people)
    tight = [(ours.tightness, other.t), (ours.smooth_tightness, other.sm), (ours.usual_tightness, other.us)]
    both([*tight, (ours.share_filled, other.sf), (ours.filled_last_month, other.lastfill)], ours.people, 1)
    both([(ours.tax_rates, other.rate)], ours.tax_rates)
    for g, firm in ours.firms.items():
        ours.shortage_part[g] = other.short[g] = luck.uniform(-0.2, 0.2) * size
        less = int(book.wallets[firm] * luck.uniform(0, size))
        book.wallets[firm] -= less
        book.wallets[ours.households] += less
        other.cash[g] -= less
        other.H += less
        for item, amounts, values in (
            (("stock", g), other.stock, other.stockv),
            (ours.machine, other.mach, other.machv),
            *((("materials", h), other.mat[g], other.matv[g]) for h in other.mat[g]),
        ):
            pair = book.things[firm, item]
            pair[:] = int(pair[0] * push()), int(pair[1] * push())
            amounts[g if item[0] != "materials" else item[1]] = pair[0]
            values[g if item[0] != "materials" else item[1]] = pair[1]
        repaid = int(book.loans[firm] * luck.uniform(-size, size))
        book.loans[firm] -= repaid
        book.loans[ours.bank] += repaid
        other.loan[g] = -book.loans[firm]
    other.lastsales = {g: ours.sales[firm] for g, firm in ours.firms.items()}
    ours.bank_capital = book.wallets[ours.bank] + book.loans[ours.bank] + book.debt[ours.bank]
    return ours, other


def compare(ours, other, month, flows, borrowed):
    book = ours.ledger
    sectors = {"hh": "households", "firms": "firms", "bank": "bank", "gov": "government"}
    for name, row in flows.items():
        if name != "New loans":
            for short, sector in sectors.items():
                mine = month.flows[NAMES.get(name, name)][sector]
                assert mine / MONEY == pytest.approx(row.get(short, 0) / MONEY, abs=0.02), (name, sector)
    for g, firm in ours.firms.items():
        wage_bill = month.payments["wages", g, "households"]
        assert wage_bill == pytest.approx(
            sum(n * ours.average_level * ours.going_wage[p] for p, n in other.jobs[g].items()) * MONEY, abs=200
        )
        for what, mine, theirs in (
            ("cash", book.wallets[firm], other.cash[g]),
            ("loan", -book.loans[firm], other.loan[g]),
            ("stock", book.things[firm, ("stock", g)][0] * MONEY // THINGS, other.stock[g] * MONEY // THINGS),
            ("value of stock", book.things[firm, ("stock", g)][1], other.stockv[g]),
            ("machines", book.things[firm, ours.machine][0] * MONEY // THINGS, other.mach[g] * MONEY // THINGS),
            ("value of machines", book.things[firm, ours.machine][1], other.machv[g]),
            ("borrowed", month.facts["borrowed"][g] * MONEY, borrowed[g] * MONEY),
            ("demand", ours.demand[g] * MONEY, other.dem[g] * MONEY),
        ):
            assert mine / MONEY == pytest.approx(theirs / MONEY, abs=0.03), (what, g)
        for h, amount in other.mat[g].items():
            assert book.things[firm, ("materials", h)][0] == pytest.approx(amount, abs=3), (g, h)
        for p, jobs in ours.jobs[firm].items():
            assert jobs == pytest.approx(other.jobs[g].get(p, 0), abs=1e-3), (g, p)
    for mine, theirs in (
        (ours.price, other.price), (ours.margin, other.margin), (ours.shortage_part, other.short),
        (ours.expected_demand, other.exp), (ours.going_wage, other.going),
        (ours.smooth_tightness, other.sm), (ours.usual_tightness, other.us), (ours.share_filled, other.sf),
        (ours.tax_rates, other.rate),
    ):  # fmt: skip
        assert mine == pytest.approx(theirs, rel=1e-5, abs=1e-7)
    assert ours.filled_last_month == pytest.approx(other.lastfill, abs=3e-5)
    assert ours.tightness == pytest.approx(other.t, abs=3e-5)  # few adverts: one piece more or less is seen
    assert book.wallets[ours.households] == pytest.approx(other.H, abs=300)
    assert book.debt[ours.bank] == pytest.approx(other.debt, abs=300)
    assert ours.asset_income_last_month == pytest.approx(other.asset, abs=300)


@pytest.mark.parametrize("size", [0.02, 0.06, 0.12])
@pytest.mark.parametrize("case", CASES)
def test_pushed_months(case, size):
    seen, compared = {"borrowed": 0, "dismissed": 0}, 0
    less = 0
    for seed in range(25):
        ours, other = pushed_pair(*CASES[case], seed, size)
        month = run_month(ours)
        flows, info = second_month.month(other)
        if info["short"]:
            continue  # the second program does not know what a firm does that gets less than it asks for
        if any(ours.losses.values()):
            continue
        compare(ours, other, month, flows, info["borrow"])
        compared += 1
        less += bool(info["renewed less"])
        for what in seen:
            seen[what] += any(month.facts[what].values())
    assert compared >= 15
    if size > 0.1:
        if case == "other settings":  # firms keep more cash there: in both programs none borrows
            del seen["borrowed"]
        assert less > 0
        assert min(seen.values()) > 0, "the push must reach these rules"


@pytest.mark.parametrize("case", CASES)
def test_five_years_after_a_push(case):
    """Small differences would grow. Only money and debt are compared, and prices."""
    ours, other = pushed_pair(*CASES[case], 1, 0.03)
    for _ in range(60):
        run_month(ours)
        second_month.month(other)
    assert ours.price == pytest.approx(other.price, rel=1e-5)
    assert ours.going_wage == pytest.approx(other.going, rel=1e-5)
    assert ours.ledger.debt[ours.bank] / MONEY == pytest.approx(other.debt / MONEY, abs=0.5)
