"""Decision rules. Each is a function that says what somebody wants; it changes nothing (REQ-98)."""

import math

from economy.ledger import split

SPARE_PAID = 0.1  # of the cash or capital above the goal, each month: REQ-44, 110
MISSING_TOO_MUCH = 0.02  # missing machines that stop the payout of profit: REQ-44
MONTHS_TO_NORMAL_LOAN = 24  # REQ-50
STOCK_IS_NORMAL = 0.05  # how far stock may be from what is wanted before the price answers: REQ-47
MOST_LEAVING = 1.5  # times the normal number: REQ-37


def extras_when_savings_follow_surplus(
    income: float, needs: float, savings: float, *, tendency: float, use_of_savings: float
) -> float:
    """Sheet 1, spending lags (REQ-21): a part of the surplus is spent, and a part of the savings."""
    surplus = income - needs
    return max(0.0, use_of_savings * savings + (tendency * surplus if surplus >= 0 else surplus))


def extras_when_people_aim_at_savings(
    income: float, needs: float, savings: float, *, tendency: float, use_of_savings: float, surplus_share: float
) -> float:
    """Sheet 2, spending keeps up (REQ-21): people aim at savings of a fixed number of months of income.

    `surplus_share` is the surplus of all households divided by their income, at the start.
    """
    wanted_savings = (1 - tendency) * surplus_share / use_of_savings * income
    return max(0.0, income - needs - use_of_savings * (wanted_savings - savings))


def firm_payout(
    profit_after_tax: float, cash: float, buffer: float, *, payout: float, missing_share: float, missing_cost: float
) -> float:
    """REQ-44. The cash is counted after all payments of the month. Missing machines come before the owners."""
    machines_missing = missing_share > MISSING_TOO_MUCH
    from_profit = 0.0 if machines_missing else max(0.0, payout * profit_after_tax)
    spare = cash - buffer - (missing_cost if machines_missing else 0.0)
    return min(from_profit + SPARE_PAID * max(0.0, spare), max(0.0, cash))


def bank_payout(profit_after_tax: float, capital: float, loans: float, *, minimum: float, target: float) -> float:
    """REQ-110. The capital is counted without the profit of this month."""
    return max(0.0, profit_after_tax + SPARE_PAID * max(0.0, capital - (minimum + target) * loans))


def loan_step(loan: float, value_of_machines: float, *, loan_share: float) -> float:
    """REQ-50. How much a firm borrows (+) or pays back (-) this month on the way to its normal loan."""
    return (loan_share * value_of_machines - loan) / MONTHS_TO_NORMAL_LOAN


def part_of_the_way(value: float, goal: float, speed: float) -> float:
    """Expected demand, smooth tightness and share filled all follow what was seen in this way (REQ-31, 35, 40)."""
    return value + speed * (goal - value)


# Firms


def planned(expected: float, stock: float, *, wanted_stock: float, correction: float) -> float:
    """REQ-41: what is expected to be sold, and a part of what the stock is short of."""
    return max(0.0, expected + correction * (wanted_stock - stock))


def pressed_margin(margin: float, first: float, *, room: float, press: float) -> float:
    """REQ-47: far above its first value a margin attracts others, and falls slowly."""
    return margin - press * max(0.0, margin - first - room)


def shortage_part(
    part: float,
    stock: float,
    wanted_stock: float,
    margin: float,
    *,
    fade: float,
    shortage_step: float,
    surplus_step: float,
    lowest_margin: float,
) -> float:
    """REQ-47: what is added to the margin for a time, because goods are missing or too many."""
    part -= part / fade
    gap = stock / wanted_stock - 1 if wanted_stock > 0 else 0.0
    if gap < -STOCK_IS_NORMAL:
        part += shortage_step * min(1.0, -gap)
    elif gap > STOCK_IS_NORMAL:
        part -= surplus_step * min(1.0, gap)
    return max(part, lowest_margin - margin)


def machines_to_buy(
    needed: float,
    has: float,
    wear: float,
    *,
    spare: float,
    build_speed: float,
    repair_speed: float,
    growth_limit: float,
) -> float:
    """REQ-43: what wears out, and a part of what is missing. With too many machines less than the wear is bought."""
    more = build_speed * (needed * (1 + spare) - has)
    if has < needed:
        more = max(more, min(repair_speed * (needed - has), growth_limit * has))
    return max(0.0, wear + more)


def new_loan(
    wanted: float,
    *,
    loan: float,
    normal: float,
    sales: float,
    capital: float,
    all_loans: float,
    minimum: float,
    service_limit: float,
    rate: float,
) -> float:
    """REQ-50: as much as the firm can carry from the sales of last month, and as the capital of the bank allows."""
    # Interest, and 1/24 of what is above the normal loan, are at most a part of the sales.
    most = service_limit * sales
    can_carry = min(most / rate, (most + normal / MONTHS_TO_NORMAL_LOAN) / (rate + 1 / MONTHS_TO_NORMAL_LOAN))
    return max(0.0, min(wanted, can_carry - loan, capital / minimum - all_loans))


# Work


def change_of_pay(smooth: float, *, usual: float, at_start: float, speed: float, limit: float) -> float:
    """REQ-35: pay rises when workers are scarcer than people are used to, and falls when jobs are."""

    def scarce(tightness: float) -> float:
        x = min(0.99, max(0.01, tightness))
        return math.log(x / (1 - x))

    change = speed * at_start * (1 - at_start) * (scarce(smooth) - scarce(usual))
    return max(-limit, min(limit, change))


def usual_tightness(usual: float, smooth: float, at_start: float, *, hold: float, habit: float) -> float:
    """REQ-35: what people are used to. With hold above 0 they never quite forget the start."""
    return part_of_the_way(usual, hold * at_start + (1 - hold) * smooth, 1 / habit)


def share_that_leaves(tightness: float, at_start: float, *, quit_rate: float, quit_floor: float) -> float:
    """REQ-37: more people leave their job when jobs are easy to find."""
    return quit_rate * (quit_floor + (1 - quit_floor) * min(MOST_LEAVING, tightness / at_start))


def dismissals(too_many: float, jobs: float, *, max_share: float) -> float:
    """REQ-31, with averages. Jobs are those at the beginning of the month."""
    return min(too_many, max_share * jobs)


def adverts(missing: float, share_filled: float, *, cap: float) -> float:
    """REQ-31: more jobs are advertised than are needed, because some stay empty."""
    return min(missing / share_filled, cap * missing)


def applicants_found(advertised: float, looking: float, match_chance: float) -> float:
    """REQ-32, with averages: advertised jobs for which at least one suitable person applied."""
    return advertised * -math.expm1(-match_chance * looking / advertised) if advertised > 0 else 0.0


# Households


def affordable_needs(costs: list[float], necessity: list[float], money: float) -> list[float]:
    """REQ-26: the share of each need that is bought. The least necessary is given up first, equal ones alike."""
    shares = [1.0] * len(costs)
    left = max(0.0, money)
    for level in sorted(set(necessity), reverse=True):
        alike = [i for i, n in enumerate(necessity) if n == level and costs[i] > 0]
        together = sum(costs[i] for i in alike)
        for i in alike:
            shares[i] = min(1.0, left / together)
        left = max(0.0, left - together)
    return shares


def mix_of_extras(
    normal: list[float], price: list[float], first_price: list[float], reaction: list[float]
) -> list[float]:
    """REQ-24: in which proportions, in units, money beyond the needs is spent."""
    return [n * (p / f) ** -r for n, p, f, r in zip(normal, price, first_price, reaction, strict=True)]


# The government and the market


def income_support(income: float, needs: float, *, line: float) -> float:
    """REQ-53: brings the income up to a share of the needs."""
    return max(0.0, line * needs - income)


def next_tax_rate(
    rate: float, at_start: float, *, debt: float, goal: float, strength: float, speed: float, highest: float
) -> float:
    """REQ-54: taxes follow the debt of the government, slowly."""
    target = min(highest, max(0.0, at_start * (1 + strength * (debt - goal) / goal)))
    return part_of_the_way(rate, target, speed)


def share_out(there: int, needs: int, others: list[int]) -> tuple[int, list[int]]:
    """REQ-65: needs first, and everybody else in the same proportion. Whole pieces."""
    for_needs = min(there, needs)
    left = there - for_needs
    return for_needs, others if sum(others) <= left else split(left, others)
