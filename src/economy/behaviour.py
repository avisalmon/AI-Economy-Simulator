"""Decision rules. Each is a function that says what somebody wants; it changes nothing (REQ-98)."""

SPARE_PAID = 0.1  # of the cash or capital above the goal, each month: REQ-44, 110
MISSING_TOO_MUCH = 0.02  # missing machines that stop the payout of profit: REQ-44
MONTHS_TO_NORMAL_LOAN = 24  # REQ-50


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
