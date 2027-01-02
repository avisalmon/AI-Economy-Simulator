"""The start in words and tables, for somebody who knows no economics. Plain letters only."""

from dataclasses import asdict
from typing import Any

from economy.engine import HARDSHIP, Month
from economy.ledger import MONEY, SECTORS, THINGS
from economy.settings import SETTINGS, Settings
from economy.setup.description import Economy
from economy.setup.start import Start

_FIELDS_NOT_USED = (
    "education", "skills", "learning_ability", "alone", "sorting", "close_to_the_edge", "reaction_to_price",
    "concentration",
)  # fmt: skip
_SETTINGS_USED = {
    "start_unemployment", "match_chance", "quit_rate", "wanted_stock", "machine_wear", "spare", "payout",
    "cash_buffer", "use_of_savings", "bank_minimum", "bank_target", "loan_share", "unemployment_benefit",
    "child_allowance", "base_rate", "loan_spread", "deposit_spread",
}  # fmt: skip


_SETTINGS_ONLY_CHECKED = {"advert_cap", "income_support_line", "lowest_margin", "wage_floor"}
_SETTINGS_OF_THE_MONTH = _SETTINGS_USED | _SETTINGS_ONLY_CHECKED | {
    "habit", "hold", "wage_speed", "smoothing", "wage_limit", "quit_floor", "max_share", "room", "shortage_step",
    "surplus_step", "fade", "press", "demand_speed", "stock_correction", "growth_limit", "build_speed", "repair_speed",
    "debt_service_limit", "debt_strength", "tax_speed",
}  # fmt: skip


def not_used_yet() -> set[str]:
    """Fields and settings that are read and checked, and change no number of the start."""
    return set(_FIELDS_NOT_USED) | (set(SETTINGS) - _SETTINGS_USED)


def numbers_of(start: Start) -> list[float]:
    def flat(value: Any) -> list[float]:
        return [n for v in value.values() for n in flat(v)] if isinstance(value, dict) else [float(value)]

    return flat(asdict(start))


def table(head: list[str], rows: list[list[str]]) -> str:
    widths = [max(len(row[i]) for row in [head, *rows]) for i in range(len(head))]
    lines = []
    for row in [head, ["-" * w for w in widths], *rows]:
        cells = [cell.rjust(w) for cell, w in zip(row, widths, strict=True)]
        lines.append("  ".join([row[0].ljust(widths[0]), *cells[1:]]))
    return "\n".join("  " + line.rstrip() for line in lines)


def start_report(economy: Economy, settings: Settings, start: Start) -> str:
    professions, products = list(economy.professions), list(economy.products)
    people = economy.everybody.people
    parts = ["THE START OF AN INVENTED ECONOMY. This is not a forecast."]

    def section(title: str, sentence: str, body: str) -> None:
        parts.append(f"{title}\n{sentence}\n\n{body}")

    section(
        "People and work",
        f"{100 * economy.start_unemployment:g}% of the people in each profession have no job. Pay is money for one "
        f"month; the average person with a job earns {start.average_level:g} times the pay of a beginner.\n"
        "Your recipes and tax rates were adjusted so that nothing moves. What the program changed, see below.",
        table(
            ["", "people", "with a job", "pay of a beginner", "average pay", *(f"jobs in {g}" for g in products),
             "in government", "in the bank"],
            [
                [p, f"{people[p]:,}", f"{start.employed[p]:,.2f}", f"{economy.professions[p].beginner_wage:,.2f}",
                 f"{start.average_wage[p]:,.2f}", *(f"{start.firm_jobs[g][p]:,.2f}" for g in products),
                 f"{economy.government.jobs.get(p, 0):,.2f}", f"{economy.bank.jobs.get(p, 0):,.2f}"]
                for p in professions
            ],
        ),
    )  # fmt: skip
    section(
        "Leaving and finding a job, in one month",
        "As many people are hired as leave. Those who leave this month are already among those who look.\n"
        "More jobs are advertised than are needed, because some stay empty: share filled = hired / advertised.\n"
        "Tightness = open jobs / (open jobs + people looking): the higher, the harder it is to find workers.",
        table(
            ["", "leave", "looking", "advertised jobs", "tightness", "share filled"],
            [
                [p, f"{start.leavers[p]:.3f}", f"{start.looking[p]:.3f}", f"{start.advertised[p]:.3f}",
                 f"{start.tightness[p]:.4f}", f"{start.share_filled[p]:.4f}"]
                for p in professions
            ],
        ),
    )  # fmt: skip
    section(
        "Products",
        "Cost and price are money for one unit, without the tax on purchases. Price = cost + margin, which is a share "
        "of the cost.",
        table(
            ["", "units made in a month", "cost", "margin", "price"],
            [
                [g, f"{start.made[g]:,.2f}", f"{start.cost[g]:.4f}", f"{economy.products[g].first_margin:.1%}",
                 f"{start.price[g]:.4f}"]
                for g in products
            ],
        ),
    )  # fmt: skip
    uses = ["households", "materials", "machines", "government"]
    section(
        "Who uses what is made, units in a month",
        "Materials and machines are bought by firms. Machines only replace worn ones.",
        table(
            ["", *uses, "together"],
            [
                [g, *(f"{start.uses[g][u]:,.2f}" for u in uses), f"{sum(start.uses[g].values()):,.2f}"]
                for g in products
            ],
        ),
    )
    section(
        "All households together, money in a month",
        "Needs must be bought. The rest of the income is spent on extras, so savings stay as they are. Both include "
        "the tax on purchases.",
        table(
            ["income", "needs", "extras"],
            [[f"{n:,.1f}" for n in (start.household_income, start.household_needs, start.household_extras)]],
        ),
    )
    sectors = ["households", "firms", "bank", "government"]
    section(
        "Who owns (+) and who owes (-), money",
        "Each row comes to 0, because every debt belongs to somebody. Small differences are only rounding.",
        table(
            ["", *sectors, "sum"],
            [
                [name.replace("_", " "), *(_money(row[s]) for s in sectors), _money(sum(row.values()))]
                for name, row in start.balance.items()
            ],
        )
        + "\n\n"
        + table(
            ["also there", "value"],
            [["the bank's own capital", _money(start.bank_capital)]]
            + [[f"{name}, of firms", _money(value)] for name, value in start.real_things.items()],
        ),
    )
    section(
        "What the program changed, and why",
        "Your recipes are multiplied so that each profession has the same unemployment; together they need as much "
        "work as you wrote.\nYour tax rates are multiplied so that the government receives what it spends.",
        table(
            ["", "you wrote", "used"],
            [
                [f"work of {p} in one unit of {g}", f"{w:.4f}", f"{w * start.recipe_scale[p]:.4f}"]
                for g in products
                for p, w in economy.products[g].work.items()
            ]
            + [
                [f"tax on {name.replace('_', ' ')}", f"{rate:.2%}", f"{start.tax_rates[name]:.2%}"]
                for name, rate in economy.government.taxes.model_dump().items()
            ],
        )
        + "\n\n  multiplied by: "
        + ", ".join(f"work of {p} {start.recipe_scale[p]:.4f}" for p in professions)
        + f", taxes {start.tax_scale:.4f}",
    )
    parts.append(
        "Not used yet\nThis start is calculated with one average household. These fields were read and checked, and "
        "change nothing here:\n  " + ", ".join(_FIELDS_NOT_USED)
    )
    parts.append("Settings\n" + _settings(settings, "acts only from month to month"))
    return "\n\n".join(parts) + "\n"


_ROWS = {  # the titles of the flow table; the reasons are those of the ledger
    "wages": "wages, before tax",
    "dividends": "dividends: profit paid to owners",
}
BETWEEN_FIRMS = ("materials", "machines")


def month_report(settings: Settings, month: Month) -> str:
    parts = [f"ONE MONTH OF AN INVENTED ECONOMY: month {month.number}, no change. This is not a forecast."]
    rows = [
        [_ROWS.get(reason, reason), *(_money(n / MONEY) if n else "" for n in (row[s] for s in SECTORS)),
         _money(sum(row.values()) / MONEY)]
        for reason, row in month.flows.items() if reason not in BETWEEN_FIRMS
    ]  # fmt: skip
    totals = [sum(row[s] for row in month.flows.values()) for s in SECTORS]
    rows.append(["change in money", *(_money(n / MONEY) for n in totals), _money(sum(totals) / MONEY)])
    parts.append(
        "What each group received (+) and paid (-), money\n"
        "Each row comes to 0: what one pays, another receives. Small differences are only rounding.\n"
        "In the last row each group is at 0 only because nothing changes. After a change groups gain or lose money,\n"
        "and the sum still stays 0.\n\n"
        + table(["", *SECTORS, "sum"], rows)
        + "\n\n  At rest a firm pays its owners all its profit after tax: the share of the setting payout, and a\n"
        "  tenth of the cash above its buffer. A lower payout means more cash in the firm, and not lower dividends."
    )
    pairs = [(why, by, to, n) for (why, by, to), n in month.payments.items() if why in BETWEEN_FIRMS]
    parts.append(
        "Between firms, money\n"
        "Inside the column of the firms, so not seen above. The firm that makes machines also buys from itself.\n\n"
        + table(
            ["what", "paid by the firm of", "to the firm of", "money"],
            [[why, by, to, _money(n / MONEY)] for why, by, to, n in pairs],
        )
    )
    most, where = month.largest_move
    thing, name = month.largest_thing_moved
    verdict = "Nothing moved" if month.nothing_moved else "SOMETHING MOVED"
    parts.append(
        "What moved during this month\n"
        f"  {verdict}. Compared: {len(month.moves)} amounts of money and debt, and {len(month.things_moved)} amounts "
        "of goods, materials and machines.\n"
        f"  Largest difference in money: {most / MONEY:.4f} ({where}). Up to {month.limit / MONEY:.4f} is rounding.\n"
        f"  Largest difference in things: {thing / THINGS:.3f} units ({name}). "
        f"Up to {month.things_limit / THINGS:.3f} is rounding."
    )
    facts = month.facts
    columns = ("planned", "made", "wanted", "sold", "in stock")
    parts.append(
        "What firms decided and what happened, units\n"
        "Wanted is what everybody would buy and could pay for. What is not delivered is missing from sold.\n\n"
        + table(
            ["", *columns, "price", "borrowed, money"],
            [
                [g, *(f"{facts[what][g]:,.2f}" for what in columns), f"{price:.4f}", f"{facts['borrowed'][g]:,.1f}"]
                for g, price in facts["price"].items()
            ],
        )
    )
    columns = ("leave", "dismissed", "hired", "out of work")
    parts.append(
        "Work, people\nPay is that of a beginner for one month.\n\n"
        + table(
            ["", *columns, "pay"],
            [
                [p, *(f"{facts[what][p]:,.3f}" for what in columns), f"{pay:.4f}"]
                for p, pay in facts["pay"].items()
            ],
        )
    )
    missing, hardship = facts["needs"]["missing"], facts["needs"]["hardship"]
    if missing < 5e-6:
        needs = "All needs were paid for and delivered."
    elif hardship:
        needs = f"{missing:.1%} of the needs were missing. That counts as hardship (more than {HARDSHIP:.0%})."
    else:
        needs = f"{missing:.1%} of the needs were missing. Up to {HARDSHIP:.0%} does not count as hardship."
    parts.append("The needs of households\n  " + needs)
    later = "not used yet; its rule comes in a later version"
    parts.append("Settings\n" + _settings(settings, later, _SETTINGS_OF_THE_MONTH))
    return "\n\n".join(parts) + "\n"


def _settings(settings: Settings, unused: str, used: set[str] = _SETTINGS_USED) -> str:
    return "\n".join(_setting(*one, unused, used) for one in settings.chosen.items()) or "  all at the first values"


def _money(value: float) -> str:
    return f"{0.0 if abs(value) < 0.05 else value:,.1f}"


def _setting(name: str, value: float, unused: str, used: set[str]) -> str:
    if name in used:
        role = "used"
    else:
        role = "only checked at the start" if name in _SETTINGS_ONLY_CHECKED else unused
    return f"  {name} {value:g}: {role}"
