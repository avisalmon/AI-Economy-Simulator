"""Decision rules. Each is a function that says what somebody wants; it changes nothing (REQ-98)."""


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
