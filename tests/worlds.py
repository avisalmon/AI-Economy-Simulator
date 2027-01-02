"""Economies for the tests, as plain dictionaries. Written by hand, never by the program."""

import copy

CORE = {
    "format": 1,
    "start_unemployment": 0.05,
    "skills": {"skill_1": {}, "skill_2": {}},
    "professions": {
        "A": {"beginner_wage": 10, "education": 12, "skills": {"skill_1": 0.8, "skill_2": 0.3}},
        "B": {"beginner_wage": 10, "education": 12, "skills": {"skill_1": 0.3, "skill_2": 0.8}},
    },
    "learning_ability": {"average": 0.5, "spread": 0.15},
    "groups": {
        "everybody": {
            "people": {"A": 500, "B": 500},
            "alone": 0.0,
            "children_in_total": 400,
            "sorting": 0.5,
            "tendency_to_spend": {"from": 0.3, "to": 0.7},
            "close_to_the_edge": 0.1,
        }
    },
    "products": {
        "X": {
            "work": {"A": 0.3, "B": 0.1},
            "materials": {"Y": 0.1},
            "machines": 20,
            "necessity": 0.8,
            "normal": {"adult": 1.0, "child": 0.5},
            "first_margin": 0.12,
            "reaction_to_price": 1,
        },
        "Y": {
            "work": {"A": 0.1, "B": 0.3},
            "materials": {},
            "machines": 20,
            "necessity": 0.3,
            "normal": {"adult": 0.8, "child": 0.4},
            "first_margin": 0.12,
            "reaction_to_price": 1,
        },
    },
    "machines_are_made_of": "Y",
    "government": {
        "taxes": {"wages": 0.2, "profits": 0.25, "purchases": 0.1, "income_from_assets": 0.2},
        "buys": {"X": 200, "Y": 200},
        "jobs": {"A": 49, "B": 49},
    },
    "bank": {"jobs": {"A": 1, "B": 1}},
    "ownership": {"concentration": 0.5},
}


def changed(world, *changes):
    """A copy of a world with some places changed: changed(CORE, ("products.X.machines", 30))."""
    new = copy.deepcopy(world)
    for path, value in changes:
        *parents, last = path.split(".")
        place = new
        for name in parents:
            place = place[name]
        place[last] = value
    return new


UNEQUAL = changed(
    CORE,
    ("professions.A.beginner_wage", 14),
    ("professions.B.beginner_wage", 9),
    ("groups.everybody.people", {"A": 600, "B": 400}),
    ("groups.everybody.tendency_to_spend", {"from": 0.4, "to": 0.8}),
    ("products.X.first_margin", 0.2),
    ("products.Y.first_margin", 0.1),
    ("products.X.machines", 30),
    ("products.Y.machines", 15),
    ("government.taxes", {"wages": 0.25, "profits": 0.3, "purchases": 0.12, "income_from_assets": 0.15}),
    ("government.jobs", {"A": 60, "B": 30}),
)
UNEQUAL_SETTINGS = {
    "loan_spread": 0.03,
    "deposit_spread": 0.005,
    "unemployment_benefit": 0.4,
    "child_allowance": 0.7,
}

UNEQUAL_PURCHASES = changed(
    CORE,
    ("professions.B.beginner_wage", 14),
    ("groups.everybody.people", {"A": 500, "B": 400}),
    ("products.Y.first_margin", 0.2),
    ("products.Y.machines", 30),
    ("products.Y.materials", {"X": 0.05}),
    ("government.buys", {"X": 200, "Y": 150}),
    ("government.jobs", {"A": 49, "B": 30}),
)

THREE = changed(
    CORE,
    ("professions.C", {"beginner_wage": 17, "education": 15, "skills": {"skill_1": 0.5, "skill_2": 0.5}}),
    ("groups.everybody.people", {"A": 420, "B": 310, "C": 270}),
    (
        "products.Z",
        {
            "work": {"A": 0.05, "B": 0.07, "C": 0.3},
            "materials": {"X": 0.04, "Y": 0.02},
            "machines": 9,
            "necessity": 0.1,
            "normal": {"adult": 0.5, "child": 0.1},
            "first_margin": 0.17,
            "reaction_to_price": 1,
        },
    ),
    ("products.X.work", {"A": 0.3, "B": 0.1, "C": 0.05}),
    ("government.buys", {"X": 120, "Y": 90, "Z": 60}),
    ("government.jobs", {"A": 30, "B": 25, "C": 20}),
    ("bank.jobs", {"C": 2}),
)
