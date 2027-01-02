"""The printed start, cell by cell: the right number under the right title (found missing by the saboteur of E1-S1)."""

from dataclasses import replace

import pytest

from economy.engine import SECTORS, open_state, run_month
from economy.ledger import MONEY
from economy.report import month_report, start_report
from economy.settings import Settings
from economy.setup.description import economy_from_dict
from economy.setup.start import calculate_start
from worlds import CORE, THREE, UNEQUAL_PURCHASES, changed

WORLD = changed(UNEQUAL_PURCHASES, ("start_unemployment", 0.0625))


def report_of(world, **chosen):
    economy, settings = economy_from_dict(world), Settings(chosen)
    start = calculate_start(economy, settings)
    return start_report(economy, settings, start), start


@pytest.fixture(scope="module")
def report():
    return report_of(WORLD, habit=60, payout=0.5, advert_cap=4)


def table_after(text, title, number=0):
    """A printed table as {row: {column: cell}}. Columns are found by the line of dashes."""
    part = text[text.index("\n" + title) :].splitlines()
    dashes = [i for i, line in enumerate(part) if line.strip() and set(line) <= {" ", "-"}][number]
    cuts, place = [], 0
    for piece in part[dashes].split():
        place = part[dashes].index(piece, place)
        cuts.append((place, place + len(piece)))
        place += len(piece)
    rows = []
    for line in [part[dashes - 1], *part[dashes + 1 :]]:
        if not line.strip():
            break
        rows.append([line[a:b].strip() for a, b in cuts])
    head, *body = rows
    return {row[0]: dict(zip(head[1:], row[1:], strict=True)) for row in body}


def n(value, digits):
    return f"{value:,.{digits}f}"


def test_people_and_work(report):
    text, s = report
    assert "6.25% of the people" in text
    assert table_after(text, "People and work")["B"] == {
        "people": "400",
        "with a job": n(375, 2),
        "pay of a beginner": "14.00",
        "average pay": "21.00",
        "jobs in X": n(s.firm_jobs["X"]["B"], 2),
        "jobs in Y": n(s.firm_jobs["Y"]["B"], 2),
        "in government": "30.00",
        "in the bank": "1.00",
    }


def test_leaving_and_finding(report):
    text, s = report
    assert table_after(text, "Leaving and finding")["A"] == {
        "leave": n(s.leavers["A"], 3),
        "looking": n(s.looking["A"], 3),
        "advertised jobs": n(s.advertised["A"], 3),
        "tightness": n(s.tightness["A"], 4),
        "share filled": n(s.share_filled["A"], 4),
    }


def test_products_and_uses(report):
    text, s = report
    assert table_after(text, "Products")["Y"] == {
        "units made in a month": n(s.made["Y"], 2),
        "cost": n(s.cost["Y"], 4),
        "margin": "20.0%",
        "price": n(s.price["Y"], 4),
    }
    for g in "XY":
        cells = {name: n(value, 2) for name, value in s.uses[g].items()}
        assert table_after(text, "Who uses")[g] == cells | {"together": n(s.made[g], 2)}


def test_money(report):
    text, s = report
    row = table_after(text, "All households together")
    assert list(row) == [n(s.household_income, 1)]
    assert row[n(s.household_income, 1)] == {"needs": n(s.household_needs, 1), "extras": n(s.household_extras, 1)}
    owned = table_after(text, "Who owns (+)")
    for name, cells in s.balance.items():
        found = owned[name.replace("_", " ")]
        assert {who: found[who] for who in cells} == {who: n(value, 1) for who, value in cells.items()}
        assert found["sum"] == "0.0"
    also = table_after(text, "Who owns (+)", number=1)
    assert also["the bank's own capital"]["value"] == n(s.bank_capital, 1)
    for name, value in s.real_things.items():
        assert also[f"{name}, of firms"]["value"] == n(value, 1)


def test_small_amounts_are_not_hidden():
    text, _ = report_of(CORE)
    assert table_after(text, "Who owns (+)", number=1)["the bank's own capital"]["value"] == "4,203.0"


def test_what_was_changed(report):
    text, s = report
    rows = table_after(text, "What the program changed")
    work = WORLD["products"]["Y"]["work"]["A"]
    assert rows["work of A in one unit of Y"] == {
        "you wrote": n(work, 4),
        "used": n(work * s.recipe_scale["A"], 4),
    }
    assert rows["tax on purchases"] == {"you wrote": "10.00%", "used": f"{s.tax_rates['purchases']:.2%}"}
    assert f"work of A {s.recipe_scale['A']:.4f}" in text and f"taxes {s.tax_scale:.4f}" in text
    assert text.index("What the program changed, see below") < text.index("Leaving and finding")


def test_every_chosen_setting_is_named_with_its_value(report):
    text, _ = report
    end = text[text.index("\nSettings") :]
    assert "payout 0.5: used" in end
    assert "habit 60: acts only from month to month" in end
    assert "advert_cap 4: only checked" in end
    assert "first values" in report_of(CORE)[0]


def test_each_cell_of_the_month_stands_under_its_title():
    economy, settings = economy_from_dict(THREE), Settings({"room": 0.1, "patience": 7})
    month = run_month(open_state(economy, settings, calculate_start(economy, settings)))
    text = month_report(settings, month)
    tables = [part.splitlines() for part in text.split("\n\n")]

    def cells(line):
        return [c.strip() for c in line.strip().split("  ") if c.strip()]

    flows = next(t for t in tables if t[0].split() == [*SECTORS, "sum"])
    for reason, row in month.flows.items():
        if reason in ("materials", "machines"):
            continue
        line = next(line for line in flows if line.strip().startswith(reason))
        for sector in SECTORS:
            end = flows[0].index(sector) + len(sector)
            shown = line[:end].split("  ")[-1].strip()
            assert shown == (f"{row[sector] / MONEY:,.1f}" if row[sector] else ""), (reason, sector)
        assert cells(line)[-1] == "0.0"
    assert cells(flows[-1]) == ["change in money", "0.0", "0.0", "0.0", "0.0", "0.0"]
    firms = next(t for t in tables if "paid by the firm of" in t[0])
    between = {key: n for key, n in month.payments.items() if key[0] in ("materials", "machines")}
    wanted = [[*key, f"{n / MONEY:,.1f}"] for key, n in between.items()]
    assert [cells(line) for line in firms[2:]] == wanted
    assert "room 0.1: used" in text and "patience 7: not used yet; its rule comes in a later version" in text
    amount, where = month.largest_move
    assert f"{amount / MONEY:.4f} ({where}). Up to {month.limit / MONEY:.4f} is rounding" in text


def test_a_month_that_moves_says_so():
    economy, settings = economy_from_dict(THREE), Settings()
    month = run_month(open_state(economy, settings, calculate_start(economy, settings)))
    assert "Nothing moved." in month_report(settings, month)
    moved = replace(month, moves=month.moves | {"loan of firm Y": -50_000}, things_moved={"stock of X, firm X": -7000})
    text = month_report(settings, moved)
    assert "SOMETHING MOVED" in text and "SOMETHING MOVED" in month_report(
        settings, replace(month, things_moved={"a": -7000, "b": 1})
    )
    assert "5.0000 (loan of firm Y)" in text
    assert "7.000 units (stock of X, firm X)" in text


def test_a_later_month_in_which_groups_gain_and_lose():
    economy, settings = economy_from_dict(THREE), Settings()
    state = open_state(economy, settings, calculate_start(economy, settings))
    state.going_wage["A"] *= 1.05
    run_month(state)
    month = run_month(state)
    text = month_report(settings, month)
    assert "month 2, no change" in text and "wages, before tax" in text
    assert f"Compared: {len(month.moves)} amounts of money and debt, and {len(month.things_moved)} amounts" in text
    totals = [sum(row[s] for row in month.flows.values()) for s in SECTORS]
    line = next(line for line in text.splitlines() if "change in money" in line)
    assert line.split()[3:] == [*(f"{0.0 if abs(n) < 500 else n / MONEY:,.1f}" for n in totals), "0.0"]
    assert any(abs(n) > MONEY for n in totals)
    small = {"wages": {"households": 20_000, "firms": -20_000, "bank": 0, "government": 0}}
    assert " 2.0 " in month_report(settings, replace(month, flows=month.flows | small))


def test_the_decisions_stand_under_their_titles():
    economy, settings = economy_from_dict(THREE), Settings()
    state = open_state(economy, settings, calculate_start(economy, settings))
    state.demand["X"] *= 1.1
    state.going_wage["C"] *= 1.05
    state.jobs[state.firms["Y"]]["B"] *= 1.2
    state.ledger.things[state.firms["Z"], ("stock", "Z")][0] = 0
    month = run_month(state)
    text = month_report(settings, month)

    def rows(title, names):
        lines = text[text.index(title) :].split("\n\n")[1].splitlines()
        return {line.split()[0]: line.split()[1:] for line in lines if line.split()[0] in names}

    facts = month.facts
    firms = rows("What firms decided", ["X", "Y", "Z"])
    for g in ("X", "Y", "Z"):
        shown = [facts[what][g] for what in ("planned", "made", "wanted", "sold", "in stock")]
        assert firms[g] == [*(f"{n:,.2f}" for n in shown), f"{facts['price'][g]:.4f}", f"{facts['borrowed'][g]:,.1f}"]
    assert len({*firms["X"]}) >= 5
    people = rows("Work", ["A", "B", "C"])
    for p in ("A", "B", "C"):
        shown = [facts[what][p] for what in ("leave", "dismissed", "hired", "out of work")]
        assert people[p] == [*(f"{n:,.3f}" for n in shown), f"{facts['pay'][p]:.4f}"]
    assert facts["dismissed"]["B"] > 0
    assert "All needs were paid for and delivered." in text
    short = replace(month, facts=facts | {"needs": {"missing": 0.083, "hardship": 1}})
    assert "8.3% of the needs were missing. That counts as hardship (more than 5%)." in month_report(settings, short)
    little = replace(month, facts=facts | {"needs": {"missing": 0.021, "hardship": 0}})
    assert "2.1% of the needs were missing. Up to 5% does not count as hardship." in month_report(settings, little)
