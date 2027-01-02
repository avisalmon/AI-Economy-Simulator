"""One month: docs/core.md, section 4, and economies in which nothing is equal (REQ-187)."""

import copy
from dataclasses import replace

import pytest

from economy import engine
from economy.behaviour import bank_payout, firm_payout, loan_step
from economy.engine import MonthStopped, open_state, run_month
from economy.ledger import MONEY, THINGS, in_units, nearest
from economy.settings import Settings
from economy.setup.description import economy_from_dict
from economy.setup.start import calculate_start
from worlds import CORE, THREE, UNEQUAL, UNEQUAL_PURCHASES, UNEQUAL_SETTINGS, changed

WORLDS = [(CORE, {}), (UNEQUAL, UNEQUAL_SETTINGS), (UNEQUAL_PURCHASES, {}), (THREE, {})]
NAMES = ["core", "unequal", "purchases", "three"]
OTHER_SETTINGS = [
    (THREE, {"base_rate": 0.03, "loan_spread": 0.025, "deposit_spread": 0.012, "payout": 0.6, "cash_buffer": 1.2,
             "loan_share": 0.07, "bank_minimum": 0.1, "bank_target": 0.06, "spare": 0.15, "wanted_stock": 0.8,
             "machine_wear": 0.004}),
    (CORE, {"payout": 0.3, "cash_buffer": 0.8}),
    (CORE, {"payout": 0.74}),
    (CORE, {"base_rate": 0.01, "deposit_spread": 0.03}),  # the rate on deposits would be below 0
]  # fmt: skip
ALL_NAMES = [*NAMES, "all settings", "low buffer", "high payout", "no interest"]


def opened(world, chosen):
    economy, settings = economy_from_dict(world), Settings(chosen)
    start = calculate_start(economy, settings)
    return open_state(economy, settings, start), start


# Only the steps that pay. What is planned, bought and who works stays as it is, so each payment can be tested alone.
HELD = [step for step in engine.STEPS if step.number in (5, 6, 8, 10, 12)]
HELD.insert(4, engine.Step(11, "the government", engine._government_borrows))


def held(state):
    return run_month(state, HELD)


# docs/core.md, section 4: households, firms, bank, government
SECTION_4 = {
    "wages": (14250.0, -12750.0, -30.0, -1470.0),
    "tax on wages": (-2822.9, 0, 0, 2822.9),
    "unemployment benefit": (375.0, 0, 0, -375.0),
    "child allowance": (639.7, 0, 0, -639.7),
    "interest on deposits": (100.6, 13.4, -114.0, 0),
    "interest on government debt": (0, 0, 176.6, -176.6),
    "interest on loans": (0, -116.8, 116.8, 0),
    "purchases by households": (-12421.7, 12421.7, 0, 0),
    "tax on purchases": (-1230.4, 0, 0, 1230.4),
    "purchases by the government": (0, 2154.5, 0, -2154.5),
    "tax on profits": (0, -426.6, -37.0, 463.6),
    "dividends": (1408.6, -1296.2, -112.4, 0),
    "tax on income from assets": (-299.0, 0, 0, 299.0),
}


def test_the_flow_table_of_the_core_example():
    state, _ = opened(CORE, {})
    flows = run_month(state).flows
    assert set(flows) == {*SECTION_4, "materials", "machines"}
    for reason, row in SECTION_4.items():
        for sector, value in zip(("households", "firms", "bank", "government"), row, strict=True):
            assert flows[reason][sector] / MONEY == pytest.approx(value, abs=0.0501), (reason, sector)
    assert all(sum(row.values()) == 0 for row in flows.values())


def expected_payments(s, world, chosen):
    """Every payment from prices, quantities and rates of the start, by member. Nothing here comes from the engine."""
    c, tax, pay = Settings(chosen), s.tax_rates, {}
    on_deposits = max(0, c["base_rate"] - c["deposit_spread"]) / 12
    firms = list(world["products"])
    maker = world["machines_are_made_of"]
    wage = s.average_wage
    for g in firms:
        pay["wages", g, "households"] = sum(s.firm_jobs[g][p] * wage[p] for p in wage)
        pay["purchases by households", "households", g] = s.uses[g]["households"] * s.price[g]
        pay["purchases by the government", "government", g] = s.uses[g]["government"] * s.price[g]
        for h in firms:
            share = world["products"][g]["materials"].get(h, 0)
            if share:
                pay["materials", g, h] = share * s.made[g] * s.price[h]
        worn = world["products"][g]["machines"] * (1 + c["spare"]) * c["machine_wear"] * s.made[g]
        pay["machines", g, maker] = worn * s.price[maker]
        pay["interest on loans", g, "bank"] = s.firms[g]["loans"] * (c["base_rate"] + c["loan_spread"]) / 12
        pay["interest on deposits", "bank", g] = s.firms[g]["cash"] * on_deposits
        pay["tax on profits", g, "government"] = s.firms[g]["profit"] * tax["profits"]
        pay["dividends", g, "households"] = s.firms[g]["profit"] * (1 - tax["profits"])
    for who, jobs in (("government", world["government"]["jobs"]), ("bank", world["bank"]["jobs"])):
        pay["wages", who, "households"] = sum(jobs.get(p, 0) * wage[p] for p in wage)
    all_wages = sum(s.employed[p] * wage[p] for p in wage)
    people = world["groups"]["everybody"]["people"]
    out = sum((people[p] - s.employed[p]) * wage[p] for p in wage)
    deposits = s.balance["deposits"]["households"]
    interest = deposits * on_deposits
    on_debt = s.balance["government_debt"]["bank"] * c["base_rate"] / 12
    bank = on_debt + sum(v for (r, *_), v in pay.items() if r == "interest on loans")
    bank -= interest + sum(v for (r, *_), v in pay.items() if r == "interest on deposits")
    bank -= pay["wages", "bank", "households"]
    bought = sum(v for (r, *_), v in pay.items() if r == "purchases by households")
    child = sum(
        p["necessity"] * p["normal"]["child"] * s.price[g] for g, p in world["products"].items()
    )  # fmt: skip
    pay["tax on wages", "households", "government"] = all_wages * tax["wages"]
    pay["unemployment benefit", "government", "households"] = out * c["unemployment_benefit"]
    pay["child allowance", "government", "households"] = (
        child * (1 + tax["purchases"]) * c["child_allowance"] * world["groups"]["everybody"]["children_in_total"]
    )
    pay["interest on deposits", "bank", "households"] = interest
    pay["interest on government debt", "government", "bank"] = on_debt
    pay["tax on purchases", "households", "government"] = bought * tax["purchases"]
    pay["tax on profits", "bank", "government"] = bank * tax["profits"]
    pay["dividends", "bank", "households"] = bank * (1 - tax["profits"])
    owners = interest + sum(v for (r, *_), v in pay.items() if r == "dividends")
    pay["tax on income from assets", "households", "government"] = owners * tax["income_from_assets"]
    return pay


@pytest.mark.parametrize(("world", "chosen"), [*WORLDS, *OTHER_SETTINGS], ids=ALL_NAMES)
def test_every_payment_by_firm(world, chosen):
    state, start = opened(world, chosen)
    month = run_month(state)
    wanted = expected_payments(start, world, chosen)
    assert set(month.payments) == set(wanted)
    for key, value in wanted.items():
        assert month.payments[key] / MONEY == pytest.approx(value, abs=0.02), key


@pytest.mark.parametrize(("world", "chosen"), [*WORLDS, *OTHER_SETTINGS], ids=ALL_NAMES)
def test_nothing_moves(world, chosen):
    state, _ = opened(world, chosen)
    month = run_month(state)
    assert 0 <= month.largest_move[0] <= (0.01 * MONEY if world is CORE else month.limit)
    assert month.limit < 0.1 * MONEY
    firms = len(world["products"])
    assert len([m for m in month.moves if m.startswith("money of")]) == firms + 1
    assert len([m for m in month.moves if m.startswith("loan")]) == firms
    assert "government debt" in month.moves
    assert month.things_moved and all(abs(n) <= 0.005 * THINGS for n in month.things_moved.values())
    assert month.nothing_moved
    purchases = sum(why == "sold" for why, *_ in month.things)
    materials = sum(each * state.price[h] for p in world["products"].values() for h, each in p["materials"].items())
    materials *= 2 + state.settings["spare"]  # each at its own price: the dearest one would hide a real move
    in_money = 0.0005 * (purchases * max(state.price.values()) + materials) * MONEY
    assert month.limit == pytest.approx(in_money + 0.5 * len(month.entries))


@pytest.mark.parametrize(("world", "chosen"), [*WORLDS, *OTHER_SETTINGS], ids=ALL_NAMES)
def test_the_opening_is_the_start(world, chosen):
    state, start = opened(world, chosen)
    book = state.ledger
    own = book.wallets[state.bank] + book.loans[state.bank] + book.debt[state.bank]
    rounded = 2 * len(state.firms) + 2
    assert own / MONEY == pytest.approx(start.bank_capital, abs=rounded / MONEY)
    assert state.bank_capital == own
    assert book.debt[state.bank] == in_units(start.balance["government_debt"]["bank"])
    last = start.balance["deposits"]["households"] - start.household_savings
    assert state.asset_income_last_month == in_units(last)
    for g, firm in state.firms.items():
        for (owner, (kind, h)), (amount, _) in book.things.items():
            if owner == firm and kind == "materials":
                each = world["products"][g]["materials"][h] * (1 + state.settings["spare"])
                assert amount == pytest.approx(each * start.made[g] * THINGS, abs=0.501)
        value = sum(v for (owner, item), (_, v) in book.things.items() if owner == firm and item[0] == "machines")
        assert value / MONEY == pytest.approx(start.firms[g]["machines"], abs=0.01)
        value = sum(v for (owner, item), (_, v) in book.things.items() if owner == firm and item[0] == "stock")
        assert value / MONEY == pytest.approx(start.firms[g]["goods in stock"], abs=0.01)
        value = sum(v for (owner, item), (_, v) in book.things.items() if owner == firm and item[0] == "materials")
        assert value / MONEY == pytest.approx(start.firms[g]["materials in hand"], abs=0.01)


def test_things_balance_over_all_firms():
    state, _ = opened(THREE, {})
    month = run_month(state)
    for g in THREE["products"]:
        lines = [e for e in month.things if e[2][1] == g]
        made = sum(n for why, _, _, n, _ in lines if why == "made")
        sold = sum(n for why, _, _, n, _ in lines if why == "sold")
        bought = sum(n for why, _, _, n, _ in lines if why == "bought")
        used = sum(n for why, _, _, n, _ in lines if why == "used")
        to_people = state.household_needs[g] + state.household_extras[g] + state.government_buys[g]
        assert sold == to_people + bought
        recipe = sum(
            p["materials"].get(g, 0) * sum(n for why, o, i, n, _ in month.things if why == "made" and i == ("stock", h))
            for h, p in THREE["products"].items()
        )
        assert used == pytest.approx(recipe, abs=2)
        assert made > 0


def test_the_bank_earns_what_its_capital_gains():
    state, _ = opened(UNEQUAL, UNEQUAL_SETTINGS)
    before = state.bank_capital
    month = run_month(state)
    book = state.ledger
    got = {k: v for k, v in month.payments.items() if k[2] == "bank"}
    paid = {k: v for k, v in month.payments.items() if k[1] == "bank"}
    assert state.bank_capital == before + sum(got.values()) - sum(paid.values())
    assert state.bank_capital == book.wallets[state.bank] + book.loans[state.bank] + book.debt[state.bank]


def test_twelve_steps_in_their_order():
    assert [step.number for step in engine.STEPS] == list(range(1, 13))
    state, _ = opened(CORE, {})
    month = run_month(state)
    when = {}
    for step, reason, *_ in month.entries:
        when.setdefault(reason, set()).add(step)
    assert when["wages"] == when["child allowance"] == when["interest on deposits"] == {6}
    assert when["purchases by households"] == when["machines"] == when["materials"] == {8}
    assert when["dividends"] == when["tax on profits"] == when["interest on loans"] == {10}
    assert {e[0] for e in month.things} == {"made", "sold", "bought", "used", "worn"}
    assert state.month == 1


def test_a_broken_balance_stops_the_run_and_says_where(monkeypatch):
    state, _ = opened(CORE, {})
    real = engine.STEPS[7]

    def broken(state, work):
        real.run(state, work)
        state.ledger.wallets[state.households] += 1

    steps = list(engine.STEPS)
    steps[7] = engine.Step(8, real.title, broken)
    monkeypatch.setattr(engine, "STEPS", steps)
    with pytest.raises(MonthStopped, match=r"month 1, step 8.*0\.0001.*mistake in the program, not in your file"):
        run_month(state)


def test_too_little_money_names_the_step():
    state, _ = opened(CORE, {})
    firm = state.firms["X"]
    take = state.ledger.wallets[firm]
    state.ledger.wallets[firm] -= take
    state.ledger.wallets[state.bank] += take
    with pytest.raises(MonthStopped, match="month 1, step 6.*firm X.*no rule for this yet; your file is not wrong"):
        held(state)


def test_months_follow_each_other():
    state, _ = opened(CORE, {})
    first = run_month(state)
    for _ in range(23):
        last = run_month(state)
    assert state.month == 24
    for key, value in first.payments.items():
        assert last.payments[key] == pytest.approx(value, abs=0.05 * MONEY), key


class TestPayouts:
    """By hand, from the review of the plan: share 0.7 of the profit, and a tenth of the cash above the buffer."""

    def test_firm(self):
        def paid(profit, cash, missing=0.0, price=0.0):
            return firm_payout(profit, cash, 5000, payout=0.7, missing_share=missing, missing_cost=price)

        assert paid(750, 6000) == pytest.approx(525 + 100)
        assert paid(750, 4000) == pytest.approx(525)
        assert paid(-200, 6000) == pytest.approx(100)
        assert paid(-200, 4000) == 0
        assert paid(750, 6000, missing=0.10, price=500) == pytest.approx(50)
        assert paid(750, 6000, missing=0.03, price=150) == pytest.approx(85)
        assert paid(750, 6000, missing=0.02, price=100) == pytest.approx(625)
        assert paid(750, 5200, missing=0.10, price=500) == 0
        assert paid(750, 300) == 300  # never more than there is

    def test_bank(self):
        # Loans 1,000, so the goal is 120. Above it a tenth is paid too; the profit of this month is not in the capital.
        assert bank_payout(30, 120, 1000, minimum=0.08, target=0.04) == pytest.approx(30)
        assert bank_payout(30, 170, 1000, minimum=0.08, target=0.04) == pytest.approx(35)
        assert bank_payout(30, 70, 1000, minimum=0.08, target=0.04) == pytest.approx(30)
        assert bank_payout(-30, 170, 1000, minimum=0.08, target=0.04) == 0

    def test_loan(self):
        assert loan_step(1400, 10000, loan_share=0.1) == pytest.approx(-400 / 24)
        assert loan_step(760, 10000, loan_share=0.1) == pytest.approx(10)


def test_rules_of_step_10_away_from_rest():
    """The engine uses them: more cash, a loan above normal, and a loss of an earlier month."""
    state, _ = opened(THREE, {})
    quiet = held(opened(THREE, {})[0]).payments
    firm, book = state.firms["Z"], state.ledger
    book.lend(firm, 100 * MONEY)
    state.losses[firm] = 50 * MONEY
    loan = -book.loans[firm]
    month = held(state)
    tax = state.tax_rates["profits"]
    interest = 100 * MONEY * (0.01 - 0.04) / 12  # on the new cash, less on the new loan
    saved = quiet["tax on profits", "Z", "government"] - month.payments["tax on profits", "Z", "government"]
    assert saved == pytest.approx(tax * (50 * MONEY - interest), abs=3)
    assert state.losses[firm] == 0
    assert loan + book.loans[firm] == pytest.approx(100 * MONEY / 24, abs=3)
    more = month.payments["dividends", "Z", "households"] - quiet["dividends", "Z", "households"]
    after_tax = interest + saved
    cash = 100 * MONEY - 100 * MONEY / 24 + after_tax
    assert more == pytest.approx(0.7 * after_tax + 0.1 * cash, abs=5)


def wealth(state, firm):
    book = state.ledger
    return book.wallets[firm] + book.loans[firm] + sum(v for (o, _), (_, v) in book.things.items() if o == firm)


def pushed(world=THREE):
    """An economy that is not at rest: machines gone, other prices, other cash."""
    state, _ = opened(world, {})
    book = state.ledger
    machine = ("machines", world["machines_are_made_of"])
    firm = state.firms["X"]
    book.take("worn", firm, machine, book.things[firm, machine][0] // 4)
    state.machines_wanted[firm] = nearest(book.things[firm, machine][0] * 0.005)
    state.price["Z"] *= 0.7
    state.household_extras["Z"] -= 5 * THINGS
    state.price[machine[1]] *= 1.1
    book.lend(state.firms["Y"], 300 * MONEY)
    return state


@pytest.mark.parametrize("make", [pushed, lambda: opened(UNEQUAL, UNEQUAL_SETTINGS)[0]], ids=["pushed", "quiet"])
def test_a_firm_gains_its_profit_less_tax_and_payout(make):
    """Calculated in a second way, from everything the firm has: the wear and the cost of sales are in it."""
    state = make()
    before = {g: wealth(state, firm) for g, firm in state.firms.items()}
    month = held(state)
    for g, firm in state.firms.items():
        tax = month.payments["tax on profits", g, "government"]
        payout = month.payments["dividends", g, "households"]
        profit = wealth(state, firm) - before[g] + tax + payout
        assert tax == pytest.approx(max(0, profit) * state.tax_rates["profits"], abs=1), g
        assert state.losses[firm] == max(0, -profit), g


def test_a_pushed_month():
    state = pushed()
    quiet = held(opened(THREE, {})[0])
    firm, book = state.firms, state.ledger
    debt = book.debt[state.bank]
    stock = book.things[firm["Z"], ("stock", "Z")][0]
    machines = book.things[firm["X"], ("machines", "Y")][0]
    capital = state.bank_capital
    month = held(state)
    assert state.losses[firm["Z"]] > 0
    assert month.payments["tax on profits", "Z", "government"] == 0
    assert month.moves["government debt"] == book.debt[state.bank] - debt > 0
    assert month.things_moved["stock of Z, firm Z"] == book.things[firm["Z"], ("stock", "Z")][0] - stock
    assert month.things_moved["stock of Z, firm Z"] == pytest.approx(5 * THINGS, abs=3)
    assert abs(book.things[firm["X"], ("machines", "Y")][0] - machines) <= 1  # only worn ones are replaced
    # Firm X has 3/4 of what it had with the spare ones, 1.1 x needed: 17.5% is missing. So no share of the profit.
    needed = state.expected_demand["X"] * THREE["products"]["X"]["machines"]
    missing = needed - machines / THINGS
    assert missing / needed == pytest.approx(0.175, abs=1e-4)
    paid = month.payments["dividends", "X", "households"]
    cash = book.wallets[firm["X"]] + paid
    costs = month.payments["wages", "X", "households"]
    costs += sum(n for (why, by, _), n in month.payments.items() if (why, by) == ("materials", "X"))
    assert paid == max(0, round(0.1 * (cash - costs - missing * state.price["Y"] * MONEY)))
    assert paid < quiet.payments["dividends", "X", "households"]
    assert state.bank_capital == capital  # it pays out all its profit, and has no more than its goal


def test_income_from_assets_waits_for_next_month():
    state = pushed()
    month = held(state)
    people = [n for (why, by, to), n in month.payments.items() if why in ("dividends", "interest on deposits")
              and to == "households"]  # fmt: skip
    assert state.asset_income_last_month == sum(people) - sum(
        n for (why, *_), n in month.payments.items() if why == "tax on income from assets"
    )


def test_missing_machines_cost_their_price():
    """Much cash, so that the payout is above 0 while machines are missing."""
    state = pushed()
    firm, book = state.firms["X"], state.ledger
    book.lend(firm, 90_000 * MONEY)
    machines = book.things[firm, ("machines", "Y")][0]
    month = held(state)
    paid = month.payments["dividends", "X", "households"]
    missing = state.expected_demand["X"] * THREE["products"]["X"]["machines"] - machines / THINGS
    costs = month.payments["wages", "X", "households"]
    costs += sum(n for (why, by, _), n in month.payments.items() if (why, by) == ("materials", "X"))
    left = book.wallets[firm] + paid - costs - missing * state.price["Y"] * MONEY
    assert paid == pytest.approx(0.1 * left, abs=2) and paid > 0


def test_a_wrong_capital_of_the_bank_stops_the_run():
    state, _ = opened(CORE, {})
    state.bank_capital += 1
    with pytest.raises(MonthStopped, match="month 1, step 12.*capital is off by -0.0001"):
        run_month(state)


def test_records_and_runs_do_not_share_anything():
    state, start = opened(THREE, {})
    before = copy.deepcopy(start)
    first = run_month(state)
    entries, things = list(first.entries), list(first.things)
    second = run_month(state)
    assert (first.entries, first.things) == (entries, things)
    assert (first.number, second.number) == (1, 2)
    for table in (state.average_wage, state.price, state.tax_rates, state.expected_demand, *state.jobs.values()):
        for name in table:
            table[name] *= 2
    assert start == before


def test_losses_of_the_bank():
    """A loss lowers its capital, adds to the loss of last month, and lowers the tax of better months."""
    state, _ = opened(THREE, {})
    bank, capital = state.bank, state.bank_capital
    state.jobs[bank]["C"] += 20
    held(state)
    first = state.losses[bank]
    assert first > 0 and state.bank_capital == capital - first
    held(state)
    assert state.losses[bank] > 1.9 * first
    assert state.bank_capital == capital - state.losses[bank]
    state.jobs[bank]["C"] -= 20
    kept = state.losses[bank]
    month = held(state)
    assert month.payments["tax on profits", "bank", "government"] == 0
    assert 0 < state.losses[bank] < kept


def test_every_firm_in_a_pushed_month_follows_what_it_had():
    state = pushed()
    book, machine, child = state.ledger, ("machines", "Y"), state.child_allowance
    state.price["X"] *= 1.2
    had = {g: (-book.loans[f], *book.things[f, machine], book.wallets[f]) for g, f in state.firms.items()}
    people = book.wallets[state.households]
    month = held(state)
    assert month.payments["child allowance", "government", "households"] == child
    assert month.moves["money of households"] == book.wallets[state.households] - people
    for g, f in state.firms.items():
        loan, machines, value, cash = had[g]
        assert -book.loans[f] - loan == pytest.approx((0.1 * value - loan) / 24, abs=2)
        assert month.moves[f"loan of firm {g}"] == -book.loans[f] - loan
        assert month.moves[f"money of firm {g}"] == book.wallets[f] - cash
        [(worn, worth)] = [(n, v) for why, o, _, n, v in month.things if why == "worn" and o == f]
        assert worn == pytest.approx(machines * 0.005, abs=0.5)
        assert worth == pytest.approx(value * worn / machines, abs=1)
        for h, each in THREE["products"][g]["materials"].items():
            bought = [n for why, o, i, n, _ in month.things if (why, o, i) == ("bought", f, ("materials", h))]
            assert bought == [pytest.approx(state.plan[g] * each, abs=0.5)]
    assert set(month.things_moved) == {
        f"{item[0]} of {item[1]}, {book.name(owner)}" for owner, item in book.things
    }  # fmt: skip


def test_the_goal_of_the_bank_follows_the_loans_after_this_month():
    state, _ = opened(THREE, {})
    book, firm = state.ledger, state.firms["X"]
    book.lend(firm, 3000 * MONEY)
    book.pay("interest on loans", firm, state.bank, 1000 * MONEY)
    state.bank_capital += 1000 * MONEY
    capital = state.bank_capital
    month = held(state)
    profit = sum(n for (_, _, to), n in month.payments.items() if to == "bank")
    profit -= sum(n for (why, by, _), n in month.payments.items() if by == "bank" and why != "dividends")
    spare = capital - 0.12 * book.loans[state.bank]
    assert month.payments["dividends", "bank", "households"] == pytest.approx(profit + 0.1 * spare, abs=2)


def test_a_government_that_spends_less_repays_debt():
    state, _ = opened(THREE, {})
    debt = state.ledger.debt[state.bank]
    state.government_buys = dict.fromkeys(state.government_buys, 0)
    month = held(state)
    assert state.ledger.debt[state.bank] < debt
    assert state.ledger.wallets[state.government] == 0
    assert [step for step, why, *_ in month.entries if why.startswith("government debt")] == [11]


def test_a_firm_repays_no_more_than_it_has():
    state, _ = opened(CORE, {})
    book, firm = state.ledger, state.firms["X"]
    book.loans[firm] -= 300_000 * MONEY
    book.loans[state.bank] += 300_000 * MONEY
    state.bank_capital += 300_000 * MONEY
    month = held(state)
    assert book.wallets[firm] == 0
    repaid = [n for _, why, by, _, n in month.entries if (why, by) == ("loan repaid", firm)]
    assert 0 < repaid[0] < 300_000 * MONEY / 24


def test_a_trace_of_a_material():
    """It rounds to nothing. The saboteur found that the run stopped."""
    state, _ = opened(changed(CORE, ("products.X.materials", {"Y": 0.0000002})), {})
    assert state.ledger.things[state.firms["X"], ("materials", "Y")] == [0, 0]
    assert run_month(state).nothing_moved


@pytest.mark.parametrize("pack", [10, 100, 280])
def test_larger_units_are_no_false_alarm(pack):
    x = CORE["products"]["X"]
    state, start = opened(
        changed(
            CORE,
            ("products.X.work", {p: n * pack for p, n in x["work"].items()}),
            ("products.X.materials", {"Y": 0.1 * pack}),
            ("products.X.machines", 20 * pack),
            ("products.X.normal", {"adult": 1 / pack, "child": 0.5 / pack}),
            ("government.buys", {"X": 200 / pack, "Y": 200}),
        ),
        {},
    )
    month = run_month(state)
    assert month.nothing_moved
    assert month.flows["purchases by households"]["firms"] / MONEY == pytest.approx(12421.7, rel=2e-4)


def test_a_change_of_old_entries_stops_the_run(monkeypatch):
    state, _ = opened(CORE, {})
    last = engine.STEPS[-1]

    def forget(state, work):
        last.run(state, work)
        state.ledger.entries.pop(0)

    monkeypatch.setattr(engine, "STEPS", [*engine.STEPS[:-1], engine.Step(12, "time passes", forget)])
    with pytest.raises(MonthStopped, match="month 1.*mistake in the program"):
        run_month(state)


def test_things_that_move_are_not_nothing():
    state, _ = opened(CORE, {})
    state.household_extras["X"] -= 50  # 0.05 units: 0.29 money
    assert not held(state).nothing_moved
    quiet = held(opened(CORE, {})[0])
    assert quiet.things_limit <= 0.02 * THINGS
    assert quiet.nothing_moved
    assert not replace(quiet, things_moved=quiet.things_moved | {"stock of X, firm X": -50}).nothing_moved
