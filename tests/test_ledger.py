"""The ledger: nothing moves without two sides, a reason, and somebody who may do it (REQ-97, 186)."""

from pathlib import Path

import pytest

from economy.ledger import REASONS, Ledger, LedgerError, average_cost, in_units, nearest, split

MODEL = (Path(__file__).parents[1] / "docs" / "data_model.md").read_text(encoding="utf-8")
HOUSE, X, Y, BANK, STATE = range(5)
STOCK = ("stock", "X")


@pytest.fixture
def ledger():
    members = [("households", ""), ("firms", "X"), ("firms", "Y"), ("bank", ""), ("government", "")]
    new = Ledger(members, wallets=[1000, 500, 300, -1800, 0], loans=[0, -40, 0, 40, 0], debt=[0, 0, 0, 90, -90])
    new.put("made", X, STOCK, 100, 250)
    new.begin_month()
    return new


def test_a_payment_moves_money_from_one_to_the_other(ledger):
    ledger.pay("wages", X, HOUSE, 200)
    assert ledger.wallets == [1200, 300, 300, -1800, 0]
    ledger.check()


@pytest.mark.parametrize(
    ("reason", "payer", "receiver", "amount", "text"),
    [
        ("bribe", X, HOUSE, 1, "unknown reason"),
        ("wages", HOUSE, X, 1, "cannot pay"),
        ("wages", X, Y, 1, "cannot receive"),
        ("new loan", BANK, X, 1, "not a payment"),
        ("wages", X, HOUSE, 1.0, "whole"),
        ("wages", X, HOUSE, True, "whole"),
        ("wages", X, HOUSE, -1, "below 0"),
        ("wages", X, HOUSE, 501, "only 0.0500"),
        ("purchases by households", HOUSE, X, 1001, "only 0.1000"),
        ("materials", X, Y, 501, "only 0.0500"),
    ],
)
def test_the_ledger_refuses(ledger, reason, payer, receiver, amount, text):
    with pytest.raises(LedgerError, match=text):
        ledger.pay(reason, payer, receiver, amount)
    assert ledger.wallets == [1000, 500, 300, -1800, 0]
    assert ledger.entries == []


def test_a_firm_may_sell_to_itself(ledger):
    ledger.pay("machines", Y, Y, 300)
    assert ledger.wallets[Y] == 300
    ledger.pay("machines", Y, Y, 301)  # more than it has: nothing leaves the wallet, so nothing is missing
    assert ledger.wallets[Y] == 300
    assert ledger.entries[-1][1:] == ("machines", Y, Y, 301)


def test_bank_and_government_may_be_below_zero(ledger):
    ledger.pay("child allowance", STATE, HOUSE, 70)
    assert ledger.wallets[STATE] == -70
    ledger.government_borrows(70)
    assert (ledger.wallets[STATE], ledger.wallets[BANK]) == (0, -1870)
    assert ledger.debt == [0, 0, 0, 160, -160]
    ledger.pay("tax on purchases", HOUSE, STATE, 30)
    ledger.government_borrows(-30)
    assert (ledger.wallets[STATE], ledger.debt[STATE]) == (0, -130)
    ledger.check()


def test_loans(ledger):
    ledger.lend(X, 60)
    assert (ledger.wallets[X], ledger.loans) == (560, [0, -100, 0, 100, 0])
    ledger.repay(X, 30)
    assert (ledger.wallets[X], ledger.loans) == (530, [0, -70, 0, 70, 0])
    ledger.check()
    with pytest.raises(LedgerError, match="owes only"):
        ledger.repay(X, 71)
    with pytest.raises(LedgerError, match="owes only 0.0000"):
        ledger.repay(Y, 1)
    ledger.lend(X, 500)
    ledger.pay("wages", X, HOUSE, 1000)
    with pytest.raises(LedgerError, match="has only 0.0030"):
        ledger.repay(X, 400)


def test_things_leave_at_average_cost(ledger):
    ledger.put("made", X, STOCK, 100, 350)  # 200 pieces, value 600
    assert ledger.take("sold", X, STOCK, 50) == 150
    assert ledger.things[X, STOCK] == [150, 450]
    assert ledger.take("sold", X, STOCK, 150) == 450
    assert ledger.things[X, STOCK] == [0, 0]
    ledger.check()
    with pytest.raises(LedgerError, match="only 0.000"):
        ledger.take("sold", X, STOCK, 1)
    with pytest.raises(LedgerError, match="unknown reason"):
        ledger.put("found", X, STOCK, 1, 1)
    with pytest.raises(LedgerError, match="unknown reason"):
        ledger.put("sold", X, STOCK, 1, 1)
    with pytest.raises(LedgerError, match="whole"):
        ledger.put("made", X, STOCK, 1.5, 1)
    with pytest.raises(LedgerError, match="whole"):
        ledger.put("made", X, STOCK, 1, 1.5)
    with pytest.raises(LedgerError, match="below 0"):
        ledger.take("sold", X, STOCK, -1)


def test_the_value_of_a_part_is_rounded_to_the_nearest_unit():
    assert average_cost(5, 1, 3) == 2  # 1.67
    assert average_cost(4, 1, 3) == 1  # 1.33
    assert average_cost(1, 1, 2) == 1  # a half goes up, as everywhere
    assert average_cost(5, 0, 0) == 0


@pytest.mark.parametrize("account", ["wallets", "loans", "debt"])
def test_what_changes_behind_the_back_of_the_ledger_is_seen(ledger, account):
    getattr(ledger, account)[BANK] += 1
    with pytest.raises(LedgerError, match=f"{account} of all together .* come to 0.0001"):
        ledger.check()
    getattr(ledger, account)[BANK] -= 1
    getattr(ledger, account)[X] += 1  # two changes that cancel: the sum is right, the history is not
    getattr(ledger, account)[Y] -= 1
    with pytest.raises(LedgerError, match="firm X"):
        ledger.check()


@pytest.mark.parametrize("part", [0, 1])
def test_things_changed_behind_the_back_of_the_ledger_are_seen(ledger, part):
    ledger.things[X, STOCK][part] += 1
    with pytest.raises(LedgerError, match="stock"):
        ledger.check()


def test_a_given_value_cannot_be_more_than_there_is(ledger):
    with pytest.raises(LedgerError, match="value"):
        ledger.take("worn", X, STOCK, 10, 251)
    with pytest.raises(LedgerError, match="value"):
        ledger.take("worn", X, STOCK, 100, 249)  # nothing would be left, and it would be worth something
    assert ledger.take("worn", X, STOCK, 10, 30) == 30
    assert ledger.things[X, STOCK] == [90, 220]
    with pytest.raises(LedgerError, match="only 0.000"):
        ledger.take("sold", Y, STOCK, 1)
    assert (Y, STOCK) not in ledger.things


@pytest.mark.parametrize("account", ["wallets", "loans", "debt"])
def test_the_check_looks_at_everybody(ledger, account):
    numbers = getattr(ledger, account)
    for one, other in ((HOUSE, X), (X, Y), (Y, BANK), (BANK, STATE)):
        numbers[one] += 1
        numbers[other] -= 1
        with pytest.raises(LedgerError, match="no payment explains"):
            ledger.check()
        numbers[one] -= 1
        numbers[other] += 1
    ledger.check()


def test_the_check_after_a_check_still_sees_everything(ledger):
    ledger.pay("wages", X, HOUSE, 10)
    ledger.check()
    ledger.pay("wages", X, HOUSE, 10)
    ledger.put("made", Y, STOCK, 5, 5)
    ledger.check()
    ledger.things[X, STOCK][0] += 1
    with pytest.raises(LedgerError, match="firm X"):
        ledger.check()


def test_a_change_of_what_was_already_checked_is_seen_at_the_end(ledger):
    ledger.pay("wages", X, HOUSE, 10)
    ledger.check()
    ledger.entries.clear()
    with pytest.raises(LedgerError, match="no payment explains"):
        ledger.check(from_the_start=True)


def test_things_that_disappear_are_seen(ledger):
    del ledger.things[X, STOCK]
    with pytest.raises(LedgerError, match="stock of X: firm X"):
        ledger.check()


def test_nothing_is_taken_from_nothing(ledger):
    ledger.put("made", Y, STOCK, 0, 16)  # wages were paid and nothing was made: the value waits for the next piece
    assert ledger.take("used", Y, STOCK, 0) == 0
    assert ledger.things[Y, STOCK] == [0, 16]


def test_the_lists_given_at_the_opening_stay_as_they_are():
    wallets = [5, -5, 0]
    members = [("households", ""), ("bank", ""), ("government", "")]
    Ledger(members, wallets=wallets, loans=[0] * 3, debt=[0] * 3).pay("interest on deposits", 1, 0, 1)
    assert wallets == [5, -5, 0]


def test_rounding():
    assert [nearest(n) for n in (0.5, 1.5, 2.5, -0.5, -2.5, 2.4999)] == [1, 2, 3, -1, -3, 2]
    assert in_units(1.00004) == 10000
    assert in_units(1.00006) == 10001
    assert in_units(0.0005, 1000) == 1
    assert in_units(-1.00006) == -10001
    assert isinstance(in_units(2.0), int)


def test_parts_add_up():
    assert split(10, [1, 1, 1]) == [4, 3, 3]  # equal fractions: the lower number first
    assert split(10, [1, 2, 3]) == [2, 3, 5]  # 1.67, 3.33, 5
    assert split(7, [0, 1]) == [0, 7]
    assert split(0, [1, 1]) == [0, 0]
    assert sum(split(1_000_003, [0.1, 0.7, 0.2, 1e-9])) == 1_000_003
    with pytest.raises(ValueError, match="nobody"):
        split(5, [0, 0])


def test_every_reason_is_a_row_of_the_data_model():
    """Who may pay is exactly who has a minus there, among the sectors of the core."""
    section = MODEL[MODEL.index("## 5. How money moves") : MODEL.index("**Changes that are not payments**")]
    rows = [[c.strip() for c in line.strip("|").split("|")] for line in section.splitlines() if line.startswith("| ")]
    names = ["households", "firms", "bank", "pension fund", "government"]
    for key, reason in REASONS.items():
        found = [row for row in rows if row[0].startswith(reason.row)]
        assert len(found) == 1, key
        cells = dict(zip(names, found[0][1:], strict=False))
        if reason.is_payment:
            for sector in reason.payers:
                assert "\u2212" in cells[sector], (key, sector)
            for sector in reason.receivers:
                assert "+" in cells[sector], (key, sector)
        else:
            assert all("+ \u2212" in cells[s] for s in reason.payers | reason.receivers), key


def test_names_of_the_rows_are_those_of_the_core_example():
    core = (Path(__file__).parents[1] / "docs" / "core.md").read_text(encoding="utf-8")
    section = core[core.index("## 4. A month") : core.index("## 5. ")]
    printed = [line.split("|")[1].strip().lower() for line in section.splitlines() if line.startswith("| ")][1:-1]
    hidden = ("materials", "machines", "income support")  # between firms, or not needed in the core
    ours = [key for key, reason in REASONS.items() if reason.is_payment and key not in hidden]
    assert ours == printed
