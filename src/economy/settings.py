"""The settings of the model: spec, chapter 1.14. A test compares this table with the document."""

import difflib
from collections.abc import Mapping
from dataclasses import dataclass

SPEC_GUESS = "ASSUMPTION (spec, 1.14)"


@dataclass(frozen=True)
class Setting:
    unit: str
    value: float
    low: float
    high: float
    source: str = SPEC_GUESS

    @property
    def is_share(self) -> bool:
        """Whether it can be written with %."""
        return self.unit.startswith(("share", "chance", "points", "per "))


SETTINGS: dict[str, Setting] = {
    "habit": Setting("months", 48, 12, 120),
    "hold": Setting("share", 0, 0, 1),
    "start_unemployment": Setting("share", 0.05, 0.03, 0.08, "decided by the owner (spec, 1.14)"),
    "match_chance": Setting("chance", 0.7, 0.5, 0.9),
    "wage_speed": Setting("per month", 0.03, 0.01, 0.05),
    "smoothing": Setting("share per month", 0.2, 0.1, 0.4),
    "wage_limit": Setting("share per month", 0.005, 0.002, 0.01),
    "wage_floor": Setting("share of the average going wage", 0.4, 0.2, 0.6),
    "quit_rate": Setting("share per month", 0.015, 0.01, 0.02),
    "quit_floor": Setting("share", 0.5, 0.3, 0.8),
    "advert_cap": Setting("number", 3, 2, 5),
    "max_share": Setting("share of jobs per month", 0.05, 0.02, 0.2),
    "patience": Setting("months", 6, 3, 12),
    "months_per_skill": Setting("months", 24, 6, 60),
    "fail_rate": Setting("share", 0.3, 0, 0.6),
    "age_loss": Setting("share", 0.3, 0, 0.6),
    "room": Setting("share of cost", 0.13, 0, 0.25),
    "lowest_margin": Setting("share of cost", 0.02, 0, 0.05),
    "shortage_step": Setting("points of margin per month", 0.005, 0.001, 0.02),
    "surplus_step": Setting("points of margin per month", 0.005, 0.001, 0.02),
    "fade": Setting("months", 12, 6, 36),
    "press": Setting("share of the excess per month", 0.02, 0.005, 0.05),
    "demand_speed": Setting("per month", 0.3, 0.05, 0.6),
    "stock_correction": Setting("share per month", 0.3, 0.1, 0.6),
    "wanted_stock": Setting("months of demand", 0.5, 0.2, 1),
    "growth_limit": Setting("share of machines per month", 0.02, 0.005, 0.03),
    "machine_wear": Setting("share per month", 0.005, 0.003, 0.01),
    "spare": Setting("share of machines", 0.1, 0.05, 0.2),
    "build_speed": Setting("share of the gap per month", 0.02, 0.005, 0.03),
    "repair_speed": Setting("share of what is missing per month", 0.04, 0.02, 0.06),
    "payout": Setting("share of profit", 0.7, 0.3, 1),
    "cash_buffer": Setting("months of costs", 1, 0.5, 3),
    "use_of_savings": Setting("share per month", 0.025, 0.0125, 0.09),
    "debt_service_limit": Setting("share of income", 0.35, 0.2, 0.5),
    "bank_minimum": Setting("share of loans", 0.08, 0.04, 0.15),
    "loan_share": Setting("share of the value of machines", 0.1, 0.03, 0.15),
    "bank_target": Setting("share of loans, above the minimum", 0.04, 0.01, 0.1),
    "debt_strength": Setting("number", 0.9, 0.2, 2),
    "tax_speed": Setting("share per month", 0.1, 0.03, 0.3),
    "unemployment_benefit": Setting("share of the last wage", 0.5, 0.2, 0.8),
    "child_allowance": Setting("share of the child's needs at starting prices", 0.5, 0, 1),
    "income_support_line": Setting("share of the household's needs", 0.7, 0, 1.1),
    "base_rate": Setting("per year", 0.02, 0, 0.05),
    "loan_spread": Setting("per year", 0.02, 0.01, 0.05),
    "deposit_spread": Setting("per year", 0.01, 0, 0.03),
    "education_bonus": Setting("per year", 0.03, 0, 0.1),
    "adult_age": Setting("years", 22, 18, 26),
    "working_life": Setting("years", 40, 35, 50),
    "return_limit": Setting("months", 120, 60, 240),
}

_LATER = "is not available yet"
IN_THE_ECONOMY_FILE = "belongs to the economy file, because it describes the economy"
NOT_YET: dict[str, str] = {
    "competition": "is part of the two sheets and cannot be set alone yet",
    "tendency": "is written in the economy file, as tendency_to_spend",
    **dict.fromkeys(
        (
            "choice_sharpness", "give_up", "training_cost", "payback_months", "home_wear", "caution", "worry_horizon",
            "loan_term", "missed_limit", "price_pull", "rate_strength", "richer_save_more", "years_after_work",
            "pension_part", "fund_cash", "years_of_profit", "spare_money", "new_money", "rate_speed", "differences",
            "switching", "home_step", "first_part", "service_months",
        ),
        _LATER,
    ),
}  # fmt: skip


def explain_unknown(name: str) -> str:
    if name in NOT_YET:
        return f"this setting {NOT_YET[name]}"
    near = difflib.get_close_matches(name.strip("<> ").lower().replace(" ", "_"), SETTINGS, n=1)
    return f"unknown setting {name!r}" + (f"; did you mean {near[0]}?" if near else "")


class Settings:
    """The first value of every setting, except those that were chosen."""

    def __init__(self, chosen: Mapping[str, float] | None = None):
        self.chosen = dict(chosen or {})
        for name, value in self.chosen.items():
            if name not in SETTINGS:
                raise KeyError(explain_unknown(name))
            if name == "start_unemployment":
                raise ValueError(f"{name} {IN_THE_ECONOMY_FILE}")
            setting = SETTINGS[name]
            if not setting.low <= value <= setting.high:
                raise ValueError(f"{name}: {value:g} is outside its range, {setting.low:g} to {setting.high:g}")

    def __getitem__(self, name: str) -> float:
        return self.chosen[name] if name in self.chosen else SETTINGS[name].value
