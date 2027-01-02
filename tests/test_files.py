"""Wrong files are refused before anything is calculated, with what is wrong and where (REQ-6, 134, 178)."""

from pathlib import Path

import pytest

from economy.setup.description import economy_from_dict
from economy.setup.reading import BadFile, read_economy, read_settings
from worlds import CORE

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


def test_all_problems_are_listed_together(tmp_path):
    message = refuse(tmp_path, TEXT.replace("necessity: 0.3", "necessity: 3").replace("skill_1: 0.8", "skil_1: 0.8"))
    assert "necessity" in message and "skil_1" in message


def test_broken_yaml_and_no_file(tmp_path):
    assert "line" in refuse(tmp_path, TEXT + "\n  : : {")
    assert "empty" in refuse(tmp_path, "")
    with pytest.raises(BadFile, match="no such file"):
        read_economy(tmp_path / "nothing.yaml")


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
    ],
)
def test_wrong_settings_are_refused(tmp_path, text, words):
    with pytest.raises(BadFile) as caught:
        read_settings(settings_file(tmp_path, text))
    for word in words:
        assert word in str(caught.value)
