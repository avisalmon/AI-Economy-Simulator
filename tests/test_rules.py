"""Each rule of the month by itself, away from rest.

The answers were worked out by hand by the economy reviewer of sprint 2, before the rules were written here.
"""

import pytest

from economy import behaviour as rules

close = pytest.approx


def test_expected_demand_and_plan():
    assert rules.part_of_the_way(1000, 1100, 0.3) == close(1030)
    assert rules.planned(1030, 400, wanted_stock=515, correction=0.3) == close(1064.5)
    assert rules.planned(100, 5000, wanted_stock=50, correction=0.3) == 0  # never below 0


@pytest.mark.parametrize(
    ("part", "margin", "stock", "expected"),
    [
        (0.006, 0.12, 400, 0.0065),  # fades by 1/12, and 20% is missing: 0.0055 + 0.001
        (0, 0.12, 650, -0.0015),  # 30% too much
        (-0.012, 0.03, 650, -0.01),  # -0.011 - 0.0015, but the two together stay at the lowest margin, 2%
        (0.006, 0.12, 480, 0.0055),  # within 5%: only fading
        (0.006, 0.12, 520, 0.0055),
        (0, 0.12, 0, 0.005),  # everything is missing: one whole step
        (0, 0.12, 5000, -0.005),  # never more than one step down
    ],
)
def test_shortage_part(part, margin, stock, expected):
    chosen = {"fade": 12, "shortage_step": 0.005, "surplus_step": 0.005, "lowest_margin": 0.02}
    assert rules.shortage_part(part, stock, 500, margin, **chosen) == close(expected)


def test_the_two_steps_are_not_the_same_setting():
    chosen = {"fade": 6, "shortage_step": 0.01, "surplus_step": 0.002, "lowest_margin": 0}
    assert rules.shortage_part(0.006, 400, 500, 0.12, **chosen) == close(0.005 + 0.002)
    assert rules.shortage_part(0.006, 650, 500, 0.12, **chosen) == close(0.005 - 0.0006)


def test_margin_under_pressure():
    assert rules.pressed_margin(0.27, 0.12, room=0.13, press=0.02) == close(0.2696)
    assert rules.pressed_margin(0.25, 0.12, room=0.13, press=0.02) == 0.25
    assert rules.pressed_margin(0.05, 0.12, room=0.13, press=0.02) == 0.05  # no pull upwards


@pytest.mark.parametrize(
    ("smooth", "expected"), [(0.3, 10.025872), (0.1, 9.961075), (0.5, 10.05), (0.05, 9.95), (0.2, 10), (0, 9.95)]
)
def test_pay(smooth, expected):
    change = rules.change_of_pay(smooth, usual=0.2, at_start=0.2, speed=0.03, limit=0.005)
    assert 10 * (1 + change) == close(expected, abs=1e-6)


def test_smooth_and_usual_tightness():
    smooth = rules.part_of_the_way(0.2, 0.25, 0.2)
    assert smooth == close(0.21)
    assert rules.usual_tightness(0.2, smooth, 0.2, hold=0, habit=48) == close(0.2002083, abs=1e-7)
    half_forgotten = 0.25 * 0.1 + 0.75 * 0.3
    assert rules.usual_tightness(0.2, 0.3, 0.1, hold=0.25, habit=10) == close(0.2 + (half_forgotten - 0.2) / 10)


def test_leaving():
    def leave(tightness):
        return 400 * rules.share_that_leaves(tightness, 0.2, quit_rate=0.015, quit_floor=0.5)

    assert leave(0.1) == close(4.5)
    assert leave(0.4) == close(7.5)  # the limit of 1.5
    assert leave(0) == close(3)
    assert leave(0.2) == close(6)


def test_advertising_hiring_and_dismissing():
    assert rules.adverts(4.97, 0.5, cap=3) == close(9.94)
    assert rules.adverts(4.97, 0.25, cap=3) == close(14.91)
    assert rules.applicants_found(10, 30, 0.7) == close(8.77544, abs=1e-5)
    assert rules.applicants_found(0, 30, 0.7) == 0
    assert rules.dismissals(30.2, 302.05, max_share=0.05) == close(15.1025)
    assert rules.dismissals(3, 302.05, max_share=0.05) == 3


@pytest.mark.parametrize(
    ("has", "buys"), [(950, 7.75), (800, 12), (600, 15), (1100, 5.5), (1300, 2.5), (2000, 0), (1000, 7)]
)
def test_machines(has, buys):
    chosen = {"spare": 0.1, "build_speed": 0.02, "repair_speed": 0.04, "growth_limit": 0.02}
    assert rules.machines_to_buy(1000, has, 0.005 * has, **chosen) == close(buys)


def test_new_loan():
    chosen = {"minimum": 0.08, "service_limit": 0.35, "rate": 0.04 / 12}

    def lent(wanted, **other):
        given = {"loan": 1000, "normal": 1000, "sales": 10_000, "capital": 120, "all_loans": 1000, **other}
        return rules.new_loan(wanted, **given, **chosen)

    assert lent(400) == close(400)
    assert lent(900) == close(500)  # the bank needs 8% of 1,500
    assert lent(900, capital=70) == 0
    assert lent(-5) == 0
    # Sales of 100: at most 35 for interest and repayment. (L - 1000) / 24 + L / 300 = 35 gives L = 1,703.70.
    assert lent(5000, sales=100, capital=10_000) == close(703.7037, abs=1e-4)
    assert lent(5000, sales=1, capital=10_000) == 0
    assert lent(5000, loan=50, sales=1, capital=10_000) == close(55)  # 0.35 of interest: a loan of 105


def test_tax_rate():
    assert rules.next_tax_rate(0.20, 0.20, debt=110, goal=100, strength=0.9, speed=0.1, highest=0.7) == close(0.2018)
    assert rules.next_tax_rate(0.20, 0.20, debt=-900, goal=100, strength=0.9, speed=0.5, highest=0.7) == close(0.10)
    assert rules.next_tax_rate(0.20, 0.20, debt=900, goal=100, strength=0.9, speed=1, highest=0.7) == close(0.7)


def test_spending():
    chosen = {"tendency": 0.5, "use_of_savings": 0.025}
    assert rules.extras_when_savings_follow_surplus(6000, 5000, 10_000, **chosen) == close(750)


def test_needs_that_cannot_be_paid():
    """X is more necessary. Needs 5,456 with tax: X 800 units at 5, and Y 240 at 4."""
    costs, necessity = [800 * 5 * 1.1, 240 * 4 * 1.1], [0.8, 0.3]
    assert rules.affordable_needs(costs, necessity, 6000) == [1, 1]
    full, part = rules.affordable_needs(costs, necessity, 5000)
    assert (full, 240 * part) == (1, close(136.364, abs=1e-3))
    part, none = rules.affordable_needs(costs, necessity, 4000)
    assert (800 * part, none) == (close(727.273, abs=1e-3), 0)
    assert rules.affordable_needs([100, 300], [0.5, 0.5], 200) == [close(0.5), close(0.5)]  # equally necessary
    assert rules.affordable_needs([0, 300], [0.9, 0.5], 0) == [1, 0]  # what costs nothing is there
    assert rules.affordable_needs(costs, necessity, -5) == [0, 0]


def test_extras_follow_prices():
    """Normal extras 200 and 560. Y costs 10% more than at the start."""
    assert rules.mix_of_extras([200, 560], [5, 4.4], [5, 4], [1, 1]) == [200, close(560 / 1.1)]
    assert rules.mix_of_extras([200, 560], [5, 4.4], [5, 4], [1, 2]) == [200, close(560 / 1.21)]


def test_goods_that_are_short():
    """1,000 pieces. Needs 600; extras 300, government 200, materials 200, machines 100."""
    assert rules.share_out(1000, 600, [300, 200, 200, 100]) == (600, [150, 100, 100, 50])
    assert rules.share_out(1000, 1200, [300, 200]) == (1000, [0, 0])
    assert rules.share_out(2000, 600, [300, 200, 200, 100]) == (600, [300, 200, 200, 100])
    assert rules.share_out(7, 0, [3, 3, 3]) == (0, [3, 2, 2])  # whole pieces, and none is lost
    assert rules.share_out(0, 0, [0, 0]) == (0, [0, 0])


def test_income_support():
    assert rules.income_support(600, 1000, line=0.7) == close(100)
    assert rules.income_support(700, 1000, line=0.7) == 0
