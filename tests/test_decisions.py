"""What the rules decide inside a month, where the second program cannot help: limits, shortages and people who are
short of money (REQ-23 to 26, 41, 46, 50, 53, 65). The rules by themselves are in test_rules.py."""

import copy

import pytest

from economy import engine
from economy.engine import Work, run_month
from economy.ledger import MONEY, THINGS
from economy.settings import SETTINGS
from test_month import opened
from test_second_month import pushed_pair
from worlds import CORE, THREE, changed


def move_cash(state, firm, left):
    """The firm keeps this much, and households get the rest."""
    book = state.ledger
    gone = book.wallets[firm] - int(left * MONEY)
    book.wallets[firm] -= gone
    book.wallets[state.households] += gone


def test_production_stops_at_the_first_limit():
    def made(push):
        state, start = opened(CORE, {})
        push(state)
        month = run_month(state)
        used = sum(n for why, o, i, n, _ in month.things if (why, o, i[0]) == ("used", 1, "materials"))
        assert used == pytest.approx(0.1 * month.facts["made"]["X"] * THINGS, abs=1)
        workers.append(state.jobs[1]["B"] / start.firm_jobs["X"]["B"])
        return month.facts["made"]["X"] / start.made["X"]

    workers = []

    def fewer_machines(state):
        state.ledger.things[1, ("machines", "Y")][0] //= 2

    def fewer_materials(state):
        state.ledger.things[1, ("materials", "Y")][0] //= 2

    def fewer_people(state):
        state.jobs[1]["B"] *= 0.5

    assert made(lambda state: None) == pytest.approx(1, abs=1e-6)
    assert made(fewer_machines) == pytest.approx(0.55, abs=1e-4)  # half of 1.1 times what is needed
    assert made(fewer_materials) == pytest.approx(0.55, abs=1e-4)
    limited = made(fewer_people)
    assert 0.5 < limited < 0.95 and limited == pytest.approx(workers[-1], abs=1e-6)


def test_what_is_bought_this_month_is_used_next_month():
    state, _ = opened(CORE, {})
    state.ledger.things[1, ("materials", "Y")][0] = 0
    month = run_month(state)
    assert month.facts["made"]["X"] == 0
    assert state.ledger.things[1, ("materials", "Y")][0] > 0
    assert run_month(state).facts["made"]["X"] > 0


def test_short_goods():
    """X is nearly gone. Needs first; who gets less pays less, and the demand remembers what was wanted."""
    state, start = opened(CORE, {})
    state.ledger.things[1, ("materials", "Y")][0] //= 4
    state.ledger.things[1, ("stock", "X")][0] = 0
    wallet = state.ledger.wallets[state.households]
    month = run_month(state)
    made, needs = month.facts["made"]["X"], 0.8 * 1200
    assert made == pytest.approx(0.275 * start.made["X"], rel=1e-3)
    assert made < needs
    assert month.facts["sold"]["X"] == pytest.approx(made)
    assert month.payments["purchases by the government", "government", "X"] == 0
    paid = month.payments["purchases by households", "households", "X"]
    assert paid == pytest.approx(made * state.price["X"] * MONEY, abs=1)
    assert state.demand["X"] == month.facts["wanted"]["X"] > start.made["X"] * 0.98
    assert state.ledger.wallets[state.households] > wallet + 0.9 * (start.uses["X"]["households"] - made) * MONEY * 5
    missing = (needs - made) * state.price["X"] / (needs * state.price["X"] + 0.3 * 960 * state.price["Y"])
    assert month.facts["needs"]["missing"] == pytest.approx(missing, rel=1e-6)
    assert month.facts["needs"]["hardship"] == 1


def test_short_goods_are_shared_by_all_others():
    state, _ = opened(THREE, {})
    firm = state.firms["Y"]
    state.ledger.things[firm, ("stock", "Y")][0] = 0
    state.ledger.things[firm, state.machine][0] //= 2
    month = run_month(state)
    left = month.facts["made"]["Y"] * THINGS - state.household_needs["Y"]
    wanted = month.facts["wanted"]["Y"] * THINGS - state.household_needs["Y"]
    assert 0 < left < wanted
    got = {
        (why, by): n / state.price["Y"] / MONEY * THINGS
        for (why, by, to), n in month.payments.items()
        if to == "Y" and why in ("materials", "machines", "purchases by the government")
    }
    asked = {
        ("purchases by the government", "government"): state.government_buys["Y"],
        **{("materials", g): state.materials_wanted[f]["Y"] for g, f in state.firms.items()
           if "Y" in state.materials_wanted[f]},
        **{("machines", g): state.machines_wanted[f] for g, f in state.firms.items()},
    }  # fmt: skip
    for key, amount in asked.items():
        assert got[key] == pytest.approx(amount * left / wanted, abs=1.1), key


def test_people_without_enough_money():
    """No savings, and nearly no income: support brings them to 70% of their needs, and the less necessary goes."""
    state, _ = opened(CORE, {})
    book = state.ledger
    book.wallets[state.bank] += book.wallets[state.households]
    book.wallets[state.households] = 0
    state.bank_capital = book.wallets[state.bank] + book.loans[state.bank] + book.debt[state.bank]
    state.asset_income_last_month = 0
    state.tax_rates["wages"] = 0.69
    state.average_level, before = 0.9, state.average_level  # people earn less, and work less
    assert before == 1.5
    month = run_month(state)
    needs = sum(engine._needs(state).values())
    income = sum(
        n if to == "households" else -n
        for (why, by, to), n in month.payments.items()
        if why in ("wages", "tax on wages", "unemployment benefit", "child allowance", "income support")
    )
    assert month.payments["income support", "government", "households"] > 0
    # The tax on purchases moved in step 11, after the needs were calculated.
    with_old_tax = needs / (1 + state.tax_rates["purchases"]) * (1 + state.first_tax_rates["purchases"])
    assert income == pytest.approx(0.7 * with_old_tax, abs=2)
    spent = sum(n for (why, *_), n in month.payments.items() if why in ("purchases by households", "tax on purchases"))
    assert spent <= income and spent == pytest.approx(income, abs=300)
    assert state.household_extras == {"X": 0, "Y": 0}
    assert state.household_needs["X"] == pytest.approx(0.8 * 1200 * THINGS * 0.7 * with_old_tax
                                                       / (0.8 * 1200 * state.price["X"] * MONEY)
                                                       / (1 + state.first_tax_rates["purchases"]), abs=3)  # fmt: skip
    assert state.household_needs["Y"] == 0
    assert month.facts["needs"]["hardship"] == 1


def test_savings_are_used_before_needs_are_cut():
    state, _ = opened(CORE, {"income_support_line": 0})
    state.tax_rates["wages"] = 0.69
    month = run_month(state)
    assert month.facts["needs"] == {"missing": pytest.approx(0, abs=1e-6), "hardship": 0}
    assert ("income support", "government", "households") not in month.payments


class TestAFirmWithoutCash:
    def test_it_borrows_what_is_missing(self):
        state, start = opened(CORE, {})
        move_cash(state, 1, 5000)
        month = run_month(state)
        needed = start.firms["X"]["cash"] - 7882.2 + 7403.1  # wages, materials and machines: the plan of sprint 2
        assert month.facts["borrowed"]["X"] == pytest.approx(needed - 5000, abs=0.2)
        assert month.facts["borrowed"]["Y"] == 0
        assert month.facts["dismissed"] == {"A": 0, "B": 0}

    def test_the_second_firm_finds_less_capital(self):
        """The bank has 4,203 and needs 8% of its loans: it can lend 17,512 more, to all firms together."""
        state, _ = opened(CORE, {})
        state.ledger.wallets[state.bank] -= 1_250 * MONEY
        state.ledger.wallets[state.households] += 1_250 * MONEY
        state.bank_capital -= 1_250 * MONEY
        move_cash(state, 1, 5000)
        move_cash(state, 2, 5000)
        month = run_month(state)
        room = (4203.05 - 1250) / 0.08 - 35025.4
        assert month.facts["borrowed"]["X"] == pytest.approx(min(room, 2403.1), abs=1)
        assert month.facts["borrowed"]["Y"] == pytest.approx(max(0, room - 2403.1), abs=1)
        assert room < 2403.1 + 2814.9

    @pytest.mark.parametrize("cash", [0, 2000, 5800, 6300, 6800])
    def test_without_a_loan_it_orders_less_and_then_dismisses(self, cash):
        """Wages are 5,898, materials 717, machines 789."""
        state, start = opened(CORE, {})
        full = sum(n * start.average_wage[p] for p, n in start.firm_jobs["X"].items())
        assert full == pytest.approx(393.19 * 15, abs=0.1)  # core.md, section 3: 302.05 + 91.14 jobs
        book = state.ledger
        lost = state.bank_capital
        book.wallets[state.bank] -= lost
        book.wallets[state.households] += lost
        state.bank_capital = 0
        move_cash(state, 1, cash)
        month = run_month(state)
        assert month.facts["borrowed"]["X"] == 0
        wages = month.payments["wages", "X", "households"] / MONEY
        materials = month.payments["materials", "X", "Y"] / MONEY
        machines = month.payments["machines", "X", "Y"] / MONEY
        assert wages + materials + machines == pytest.approx(cash, abs=0.02)
        assert wages + materials + machines <= cash + 1e-9
        assert wages == pytest.approx(min(cash, full), abs=0.02)
        assert materials == pytest.approx(min(max(0, cash - full), 716.8), abs=0.06)
        assert (sum(month.facts["dismissed"].values()) > 0) == (cash < 5897)
        people = sum(sum(jobs.values()) for jobs in state.jobs.values())
        assert people + sum(state.out_of_work.values()) == pytest.approx(1000)


def test_dismissing_starts_when_more_stay_than_are_needed():
    """7.125 of 475 leave, 1.5%. A plan that needs 1.4% less dismisses nobody, and one that needs 1.6% less does."""

    def dismissed(less):
        state, _ = opened(CORE, {"demand_speed": 0.3, "stock_correction": 0.1})
        for g in state.firms:
            stock = state.ledger.things[state.firms[g], ("stock", g)]
            stock[0] += int(state.plan[g] * less / 0.1)
        return sum(run_month(state).facts["dismissed"].values())

    assert dismissed(0.0149) == 0
    assert dismissed(0.0151) == pytest.approx(0.0001 * (475 - 50) * 2, rel=0.02)


def test_each_step_changes_its_own_fields_and_no_others():
    """From a pushed state, because at rest a step that does nothing looks right (REQ-181)."""
    firms = {"expected_demand", "plan", "margin", "shortage_part", "price", "machines_wanted", "materials_wanted"}
    work = {"smooth_tightness", "going_wage", "usual_tightness", "share_filled", "jobs", "filled_last_month",
            "tightness", "average_wage", "out_of_work"}  # fmt: skip
    own = {
        1: set(), 2: firms, 3: work,
        4: {"jobs", "out_of_work", "machines_wanted", "materials_wanted"}, 5: {"ledger"}, 6: {"ledger"},
        7: {"household_needs", "household_extras"}, 8: {"ledger", "demand", "sales"}, 9: set(),
        10: {"ledger", "bank_capital", "asset_income_last_month", "losses"}, 11: {"ledger", "tax_rates"},
        12: {"ledger"},
    }  # fmt: skip
    state, _ = pushed_pair(THREE, {"room": 0}, 3, 0.1)
    state.losses[state.firms["X"]] = 5
    state.tax_rates["purchases"] = 0.5  # people become poor enough to change what they need
    move_cash(state, 1, 3000)
    settings, economy = copy.deepcopy(state.settings.chosen), state.economy.model_copy(deep=True)
    seen = {}

    def watched(step):
        def run(state, work):
            before = {k: copy.deepcopy(v) for k, v in vars(state).items() if k not in ("economy", "settings", "ledger")}
            entries = len(state.ledger.entries), len(state.ledger.thing_entries)
            step.run(state, work)
            seen[step.number] = {k for k, v in before.items() if v != getattr(state, k)}
            if entries != (len(state.ledger.entries), len(state.ledger.thing_entries)):
                seen[step.number].add("ledger")

        return engine.Step(step.number, step.title, run)

    run_month(state, [watched(step) for step in engine.STEPS])
    assert seen[7] >= {"household_extras"}
    seen[7].add("household_needs")  # they change only when people cannot pay for them
    seen[10].add("bank_capital")  # only when it is not at its goal
    assert seen == own
    assert state.settings.chosen == settings and state.economy == economy


MONTHLY = [
    "habit", "hold", "match_chance", "wage_speed", "smoothing", "wage_limit", "wage_floor", "quit_rate", "quit_floor",
    "advert_cap", "max_share", "room", "lowest_margin", "shortage_step", "surplus_step", "fade", "press",
    "demand_speed", "stock_correction", "growth_limit", "build_speed", "repair_speed", "debt_service_limit",
    "debt_strength", "tax_speed", "income_support_line", "bank_minimum",
]  # fmt: skip


@pytest.mark.parametrize("name", MONTHLY)
def test_every_setting_of_the_month_changes_something(name):
    """Two pushed months with another value. Each of these settings has a rule that the push reaches."""

    def after(chosen):
        state, _ = opened(CORE, {})
        state.settings.chosen.update(chosen)  # the start stays the same
        book = state.ledger
        state.tightness.update({"A": 0.5, "B": 0.02})
        state.margin["X"] = 0.4
        state.margin["Y"] = 0.03
        state.shortage_part["Y"] = -0.02
        state.going_wage["B"] = 4.1
        state.share_filled["A"] = 0.1
        state.jobs[1]["A"] *= 0.8
        state.expected_demand["Y"] *= 0.8
        book.things[1, ("stock", "X")][0] //= 3
        book.things[1, state.machine][0] = int(book.things[1, state.machine][0] * 0.8)
        book.things[2, ("stock", "Y")][0] *= 3
        state.sales[1] = 1_000 * MONEY
        if name != "match_chance":  # a firm that cannot pay dismisses whoever it found
            move_cash(state, 1, 1000)
        move_cash(state, 2, 1)
        if name == "surplus_step":
            state.margin["Y"] = 0.12
        if name == "match_chance":
            state.share_filled["A"] = 1
        if name == "income_support_line":
            state.tax_rates["wages"] = 0.69
            state.asset_income_last_month = 0
        run_month(state)
        run_month(state)
        return [*book.wallets, *book.loans, *book.debt, *state.price.values(), *state.going_wage.values()]

    setting = SETTINGS[name]
    assert after({name: setting.low}) != pytest.approx(after({name: setting.high}), rel=1e-9)


def test_a_trace_of_machines():
    """Found by the saboteur: less than one piece is needed, so none is there, and none is missing."""
    state, _ = opened(changed(CORE, ("products.X.machines", 0.0000003)), {})
    month = run_month(state)
    assert month.nothing_moved
    assert month.facts["made"]["X"] > 1000


def test_more_materials_than_can_be_used_are_not_sent_back():
    state, _ = opened(CORE, {})
    state.ledger.things[1, ("materials", "Y")][0] *= 5
    month = run_month(state)
    assert state.materials_wanted[1] == {"Y": 0}
    assert ("materials", "X", "Y") not in month.payments or month.payments["materials", "X", "Y"] == 0


def test_firms_never_count_on_fewer_than_one_advert_in_twenty():
    """REQ-31: otherwise a few bad months would make them advertise without end."""
    state, _ = opened(CORE, {})
    state.share_filled["A"], state.filled_last_month["A"] = 0.01, 0.0
    run_month(state)
    assert state.share_filled["A"] == 0.05


def test_the_loan_is_limited_by_the_sales_of_last_month():
    """The first month uses those of the start, and later months what was really sold."""
    state, start = opened(CORE, {})
    assert state.sales[1] == pytest.approx(start.made["X"] * state.price["X"] * MONEY, rel=1e-6)
    month = run_month(state)
    sold = sum(n for (_, _, to), n in month.payments.items() if to == "X") - month.payments[
        "interest on deposits", "bank", "X"]  # fmt: skip
    assert state.sales[1] == sold


@pytest.mark.parametrize(("part", "hardship"), [(0.97, 0), (0.93, 1)])
def test_hardship_is_more_than_5_percent(part, hardship):
    state, _ = opened(CORE, {})
    work = Work()
    state.ledger.begin_month()
    for step in engine.STEPS[:8]:
        if step.number == 8:  # only a part of the needs is there
            for g, firm in state.firms.items():
                state.ledger.things[firm, ("stock", g)][0] = int(state.household_needs[g] * part)
        state.ledger.step = step.number
        step.run(state, work)
    assert work.facts["needs"] == {"missing": pytest.approx(1 - part, abs=1e-5), "hardship": hardship}


@pytest.mark.parametrize("why", ["no capital", "no sales", "nothing"])
def test_the_normal_loan_has_the_same_two_conditions(why):
    """REQ-50. The firm has repaid a part of its normal loan, and would take it again in step 10."""
    state, _ = opened(CORE, {})
    book = state.ledger
    people, bank = state.households, state.bank
    for firm in state.firms.values():
        book.loans[bank] -= 2400 * MONEY
        book.loans[firm] += 2400 * MONEY
    lost = {"no capital": state.bank_capital, "nothing": 0, "no sales": 0}[why]
    state.bank_capital -= lost
    book.wallets[bank] += 4800 * MONEY - lost
    book.wallets[people] += lost - 4800 * MONEY
    if why == "no sales":
        state.demand = dict.fromkeys(state.demand, 0.0)
        state.household_needs = dict.fromkeys(state.household_needs, 0)
        state.household_extras = dict.fromkeys(state.household_extras, 0)
        state.government_buys = dict.fromkeys(state.government_buys, 0)
        state.materials_wanted = {f: dict.fromkeys(w, 0) for f, w in state.materials_wanted.items()}
        state.machines_wanted = dict.fromkeys(state.machines_wanted, 0)
    before = -book.loans[1]
    steps = [s for s in engine.STEPS if s.number in (5, 6, 8, 10, 11, 12)]
    run_month(state, steps)
    step = -book.loans[1] - before
    assert step == (pytest.approx(100 * MONEY, abs=2) if why == "nothing" else 0)
