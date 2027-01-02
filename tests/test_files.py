"""Wrong files are refused before anything is calculated, with what is wrong and where (REQ-6, 134, 178)."""

from pathlib import Path

import pytest

from economy.setup.description import Refused, economy_from_dict
from economy.setup.reading import BadFile, read_economy, read_settings
from worlds import CORE, changed

EXAMPLE = Path(__file__).parents[1] / "examples" / "core" / "economy.yaml"
TEXT = EXAMPLE.read_text(encoding="utf-8")


def test_the_example_is_the_core_economy():
    assert read_economy(EXAMPLE) == economy_from_dict(CORE)


def refuse(tmp_path, text):
    path = tmp_path / "economy.yaml"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(BadFile) as caught:
        read_economy(path)
    return str(caught.value)


def line_of(text, part):
    return next(i for i, line in enumerate(text.splitlines(), 1) if part in line)


A = "A: {beginner_wage: 10, education: 12,"
CASES = [
    ("unknown field", "necessity: 0.8", "necesity: 0.8", ["necesity", "necessity"]),
    ("written twice", "    machines: 20\n    necessity: 0.8", "    machines: 20\n    machines: 30\n    necessity: 0.8", ["twice"]),
    ("missing", "    necessity: 0.8\n", "", ["products.X.necessity", "missing"]),
    ("text for a number", "children_in_total: 400", "children_in_total: many", ["children_in_total", "many"]),
    ("thousands", "children_in_total: 400", 'children_in_total: "1,000"', ["1,000", "1000"]),
    ("thousands inside braces", "A: {beginner_wage: 10,", "A: {beginner_wage: 1,000,", ["professions.A.000", "comma inside a number"]),
    ("decimal comma", "machines: 20", "machines: 1,5", ["products.X.machines", "1.5"]),
    ("zero in front", "{A: 500, B: 500}", "{A: 0500, B: 500}", ["people.A", "write 500"]),
    ("old form of time", "beginner_wage: 10", "beginner_wage: 1:30", ["beginner_wage", "1:30"]),
    ("with an e", "children_in_total: 400", "children_in_total: 4e2", ["write 400"]),
    ("without end", "machines: 20", "machines: .inf", ["machines", ".inf"]),
    ("not a number", "machines: 20", "machines: .nan", ["machines", ".nan"]),
    ("% for a count", "children_in_total: 400", "children_in_total: 40%", ["children_in_total", "40%"]),
    ("no pay", "beginner_wage: 10", "beginner_wage: 0", ["beginner_wage", "above 0"]),
    ("no format", "format: 1\n", "", ["format", "missing"]),
    ("no child", "adult: 1.0, child: 0.5", "adult: 1.0", ["products.X.normal.child", "missing"]),
    ("no jobs of the bank", "bank:\n  jobs: {A: 1, B: 1}", "bank: {}", ["bank.jobs", "missing"]),
    ("no tax on assets", ", income_from_assets: 20%", "", ["income_from_assets", "missing"]),
    ("unemployment outside its range", "start_unemployment: 5%", "start_unemployment: 50%", ["start_unemployment", "0.03 to 0.08"]),
    ("unknown profession in work", "work: {A: 0.3, B: 0.1}", "work: {A: 0.3, B: 0.1, Q: 5}", ["products.X.work.Q", "profession"]),
    ("unknown product bought", "buys: {X: 200, Y: 200}", "buys: {X: 200, Q: 200}", ["government.buys.Q", "product"]),
    ("unknown profession in the bank", "jobs: {A: 1, B: 1}", "jobs: {A: 1, Q: 1}", ["bank.jobs.Q", "profession"]),
    ("people of no profession", "{A: 500, B: 500}", "{A: 500, B: 500, Q: 9}", ["people.Q", "profession"]),
    ("a form of the input model that comes later", "{from: 0.3, to: 0.7}", "{average: 0.5, spread: 0.1}", ["tendency_to_spend.average", "not available here"]),
    ("no space after a colon", "people: {A: 500, B: 500}", "people: {A:500, B: 500}", ["space"]),
    ("20 for a share", "first_margin: 12%\n    reaction_to_price: 1\n  Y:", "first_margin: 12\n    reaction_to_price: 1\n  Y:", ["first_margin", "12%"]),
    ("necessity above 1", "necessity: 0.8", "necessity: 8", ["necessity", "0 to 1"]),
    ("unknown profession", "buys: {X: 200, Y: 200}          # units a month\n  jobs: {A: 49, B: 49}", "buys: {X: 200, Y: 200}\n  jobs: {A: 49, D: 49}", ["government.jobs.D", "profession"]),
    ("unknown product", "materials: {Y: 0.1}", "materials: {W: 0.1}", ["products.X.materials.W", "product"]),
    ("unknown skill", A + " skills: {skill_1: 0.8", A + " skills: {skil_1: 0.8", ["skil_1", "skill_1"]),
    ("unknown maker of machines", "machines_are_made_of: Y", "machines_are_made_of: Q", ["machines_are_made_of", "Q"]),
    ("people without a profession", "people: {A: 500, B: 500}", "people: {A: 500}", ["people", "B"]),
    ("negative people", "people: {A: 500, B: 500}", "people: {A: -5, B: 500}", ["people.A", "-5"]),
    ("half a person", "people: {A: 500, B: 500}", "people: {A: 499.5, B: 500}", ["people.A", "whole"]),
    ("from above to", "{from: 0.3, to: 0.7}", "{from: 0.7, to: 0.3}", ["tendency_to_spend"]),
    ("wrong format", "format: 1", "format: 2", ["format", "1"]),
    ("not available yet", "machines_are_made_of: Y", "machines_are_made_of: Y\noutside_world: {}", ["outside_world", "not available yet"]),
    ("a guess", "machines: 20\n    necessity: 0.8", "machines: {low: 10, expected: 20, high: 30}\n    necessity: 0.8", ["machines", "not available yet"]),
    ("two groups", "\nproducts:", "\n  second: {people: {A: 1, B: 1}}\nproducts:", ["second", "not available yet"]),
]  # fmt: skip


@pytest.mark.parametrize(("old", "new", "words"), [c[1:] for c in CASES], ids=[c[0] for c in CASES])
def test_a_wrong_file_is_refused(tmp_path, old, new, words):
    assert TEXT.count(old) >= 1
    message = refuse(tmp_path, TEXT.replace(old, new, 1))
    for word in words:
        assert word in message
    assert "economy.yaml, line " in message


def test_the_line_is_the_right_one(tmp_path):
    text = TEXT.replace("necessity: 0.3", "necessity: 3")
    assert f"line {line_of(text, 'necessity: 3')}:" in refuse(tmp_path, text)


def lines_in(message):
    return [int(part.split("line ")[1].split(":")[0]) for part in message.splitlines()]


def test_all_problems_are_listed_together_in_order(tmp_path):
    text = TEXT.replace("necessity: 0.3", "necessity: 3").replace("skill_1: 0.8", "skil_1: 0.8")
    text = text.replace("jobs: {A: 1, B: 1}", "jobs: {A: 1, Q: 1}").replace("alone: 0%", "alone: 0%\n    alone: 1%")
    message = refuse(tmp_path, text)
    for word in ("necessity", "skil_1", "bank.jobs.Q", "twice"):
        assert word in message
    assert lines_in(message) == sorted(lines_in(message)) and len(set(lines_in(message))) == 4


def test_lines_of_other_problems(tmp_path):
    # Missing: the line of the part it is missing from.
    text = TEXT.replace("    necessity: 0.8\n", "")
    assert f"line {line_of(text, '  X:')}: products.X.necessity" in refuse(tmp_path, text)
    # Written twice: the message names the second line.
    text = TEXT.replace("    machines: 20\n", "    machines: 20\n    machines: 30\n", 1)
    assert f"second time in line {line_of(text, 'machines: 30')}" in refuse(tmp_path, text)
    # Broken YAML.
    text = TEXT + "\nx: [1\ny: 2\n"
    assert f"line {len(text.splitlines())}:" in refuse(tmp_path, text)
    # A value on the next line: the line of the name.
    text = TEXT.replace("skills: {skill_1: {}, skill_2: {}}", "skills:\n  7")
    assert f"line {line_of(text, 'skills:')}: skills:" in refuse(tmp_path, text)


def test_not_from_a_file():
    assert economy_from_dict(changed(CORE, ("products.X.first_margin", "0.5%"))).products["X"].first_margin == 0.005
    with pytest.raises(Refused, match="not a number"):
        economy_from_dict(changed(CORE, ("products.X.machines", True)))
    for endless in (float("nan"), float("inf")):
        with pytest.raises(Refused, match="products.X.machines"):
            economy_from_dict(changed(CORE, ("products.X.machines", endless)))
    with pytest.raises(Refused, match="at least one group"):
        economy_from_dict(changed(CORE, ("groups", {})))


def test_hints_offer_only_what_is_allowed(tmp_path):
    def hint(old, new):
        text = refuse(tmp_path, TEXT.replace(old, new, 1))
        return text.partition("it must be ")[2].strip()

    old = "start_unemployment: 5%"
    assert hint(old, "start_unemployment: 5").startswith("from 0.03 to 0.08 (3% to 8%). Did you mean 5%?")
    assert hint(old, "start_unemployment: 50") == "from 0.03 to 0.08 (3% to 8%)"
    assert hint("necessity: 0.8", "necessity: 8") == "from 0 to 1. Did you mean 8% or 0.8?"


@pytest.mark.parametrize("name", ["bank", "households", "firms", "government", '""', '" "'])
def test_names_of_the_model_are_not_for_products(tmp_path, name):
    message = refuse(tmp_path, TEXT.replace("  X:\n", f"  {name}:\n", 1).replace("{X: 200", f"{{{name}: 200", 1))
    assert "choose another name" in message


def test_broken_yaml_and_no_file(tmp_path):
    assert "line" in refuse(tmp_path, TEXT + "\n  : : {")
    assert "empty" in refuse(tmp_path, "")
    with pytest.raises(BadFile, match="no such file"):
        read_economy(tmp_path / "nothing.yaml")
    with pytest.raises(BadFile, match="folder"):
        read_economy(tmp_path)


def test_names_that_yaml_would_change(tmp_path):
    # PyYAML turns no and on into false and true. Here they are names of professions.
    text = TEXT.replace("A:", "no:").replace("B:", "on:")
    path = tmp_path / "economy.yaml"
    path.write_text(text, encoding="utf-8-sig")  # Notepad can add a hidden mark
    assert list(read_economy(path).professions) == ["no", "on"]


def test_percent_and_decimal_are_the_same(tmp_path):
    path = tmp_path / "economy.yaml"
    path.write_text(TEXT.replace("20%", "0.2").replace("12%", "0.12"), encoding="utf-8")
    assert read_economy(path) == read_economy(EXAMPLE)


def settings_file(tmp_path, text):
    path = tmp_path / "run.yaml"
    path.write_text(text, encoding="utf-8")
    return path


def test_settings_file(tmp_path):
    settings = read_settings(settings_file(tmp_path, "format: 1\nsettings: {quit_rate: 1%, habit: 60}\n"))
    assert (settings["quit_rate"], settings["habit"]) == (0.01, 60)
    assert settings["match_chance"] == 0.7
    assert set(settings.chosen) == {"quit_rate", "habit"}


@pytest.mark.parametrize(
    ("text", "words"),
    [
        ("format: 1\nsettings:\n  quit_rate: 50%\n", ["line 3", "quit_rate"]),
        ("format: 1\nsettings: {quit_rat: 1%}\n", ["quit_rat", "quit_rate"]),
        ("format: 1\nsettings: {pension_part: 10%}\n", ["pension_part", "not available yet"]),
        ("format: 1\nsettings: {start_unemployment: 6%}\n", ["start_unemployment", "economy file"]),
        ("settings: {}\n", ["format", "missing"]),
        ("format: 2\nsettings: {}\n", ["format", "2"]),
        ("format: 1\nsetings: {quit_rate: 1%}\n", ["setings", "unknown field"]),
        ("format: 1\nquit_rate: 1%\n", ["quit_rate", "under settings"]),
        ("format: 1\nsettings: [1]\n", ["settings", "expected"]),
        ("format: 1\nsettings: {patience: 20}\n", ["patience", "3 to 12"]),
        ("format: 1\nsettings: {QUIT_RATE: 1%}\n", ["did you mean quit_rate"]),
        ("format: 1\nsettings: {<QUIT RATE>: 1%}\n", ["did you mean quit_rate"]),
        ("format: 1\nsettings: {payout: 1.5}\n", ["from 0.3 to 1 (30% to 100%)"]),
        ("format: 1\nsettings:\n\tpayout: 1\n", ["line 3", "spaces, not tabs"]),
        ("format: 1\nsettings: {payout: 1\nhabit: 50\n", ["look also at the line before"]),
        ("format: 1\nsettings: {habit: 030}\n", ["habit", "write 30"]),
    ],
)
def test_wrong_settings_are_refused(tmp_path, text, words):
    with pytest.raises(BadFile) as caught:
        read_settings(settings_file(tmp_path, text))
    for word in words:
        assert word in str(caught.value)
    assert "20%" not in str(caught.value)  # no hint about percent for a number of months
