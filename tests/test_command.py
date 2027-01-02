"""The command, run as a user runs it: as a separate process (REQ-178)."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from economy.engine import MonthStopped
from economy.report import not_used_yet, numbers_of, start_report
from economy.settings import SETTINGS, Settings
from economy.setup.description import economy_from_dict
from economy.setup.start import calculate_start
from worlds import CORE, changed

ROOT = Path(__file__).parents[1]
EXAMPLE = ROOT / "examples" / "core" / "economy.yaml"


def run(*arguments, folder):
    command = [sys.executable, "-m", "economy", *map(str, arguments)]
    return subprocess.run(command, capture_output=True, cwd=folder, timeout=60)


def test_shows_the_start(tmp_path):
    result = run("show-start", EXAMPLE, folder=tmp_path)
    assert result.returncode == 0, result.stderr
    text = result.stdout.decode("ascii")  # plain letters only, so it can go into a file on any computer
    for part in ("5.7777", "4.9947", "1,435.10", "302.05", "7.499", "-136,772.8", "105,950.5", "not a forecast"):
        assert part in text
    assert "close_to_the_edge" in text[text.index("Not used yet") :]


def test_settings_file_is_used(tmp_path):
    settings = tmp_path / "my settings.yaml"
    settings.write_text("format: 1\nsettings: {quit_rate: 1%}\n", encoding="utf-8")
    result = run("show-start", EXAMPLE, "--settings", settings, folder=tmp_path)
    assert b"4.750" in result.stdout  # 1% of 475 people leave
    assert b"7.125" not in result.stdout


def test_shows_one_month(tmp_path):
    result = run("show-month", EXAMPLE, folder=tmp_path)
    assert result.returncode == 0, result.stderr
    text = result.stdout.decode("ascii")
    for part in ("-12,750.0", "2,822.9", "-1,296.2", "962.8", "not a forecast", "Nothing moved", "7.125"):
        assert part in text
    bad = tmp_path / "bad.yaml"
    bad.write_text("format: 1\n", encoding="utf-8")
    assert run("show-month", bad, folder=tmp_path).returncode == 2


def test_the_month_uses_the_settings_file(tmp_path):
    settings = tmp_path / "s.yaml"
    settings.write_text("format: 1\nsettings: {unemployment_benefit: 0.4}\n", encoding="utf-8")
    text = run("show-month", EXAMPLE, "--settings", settings, folder=tmp_path).stdout.decode("ascii")
    assert "300.0" in next(line for line in text.splitlines() if "unemployment benefit" in line)
    settings.write_text("format: 1\nsettings: {payout: 0.9}\n", encoding="utf-8")
    result = run("show-month", EXAMPLE, "--settings", settings, folder=tmp_path)
    assert result.returncode == 2
    assert b"s.yaml" in result.stderr and b"Raise cash_buffer first" in result.stderr


def test_files_in_the_wrong_place(tmp_path):
    example = ROOT / "examples" / "core" / "settings.yaml"
    result = run("show-start", example, folder=tmp_path)
    assert result.returncode == 2
    assert b"looks like a settings file. Give it after --settings" in result.stderr
    assert result.stderr.count(b"\n") <= 3
    result = run("show-start", EXAMPLE, "--settings", EXAMPLE, folder=tmp_path)
    assert b"looks like an economy file" in result.stderr and result.stderr.count(b"\n") <= 3


def test_a_stop_is_not_a_bad_file(monkeypatch, capsys):
    from economy import __main__ as command

    def broken(state):
        raise MonthStopped("STOPPED in month 1, step 8")

    monkeypatch.setattr(command, "run_month", broken)
    assert command.main(["show-month", str(EXAMPLE)]) == 3
    seen = capsys.readouterr()
    assert seen.out == "" and "STOPPED in month 1, step 8" in seen.err


def test_names_in_other_letters_go_into_a_file(tmp_path):
    name = "\u05de\u05d5\u05e8\u05d4"
    world = tmp_path / "world.yaml"
    world.write_text(EXAMPLE.read_text(encoding="utf-8").replace("A:", f"{name}:"), encoding="utf-8")
    output = tmp_path / "start.txt"
    plain = {k: v for k, v in os.environ.items() if k not in ("PYTHONIOENCODING", "PYTHONUTF8")}  # as on a new computer
    with output.open("wb") as file:
        command = [sys.executable, "-m", "economy", "show-start", str(world)]
        result = subprocess.run(command, stdout=file, stderr=subprocess.PIPE, env=plain, timeout=60)
    assert (result.returncode, result.stderr) == (0, b"")
    assert name in output.read_text(encoding="utf-8")


def test_wrong_file(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("format: 1\n", encoding="utf-8")
    result = run("show-start", bad, folder=tmp_path)
    assert result.returncode == 2
    assert b"missing" in result.stderr and b"Traceback" not in result.stderr
    assert result.stdout == b""


def test_impossible_start(tmp_path):
    bad = tmp_path / "many.yaml"
    text = EXAMPLE.read_text(encoding="utf-8").replace("children_in_total: 400", "children_in_total: 2500")
    bad.write_text(text, encoding="utf-8")
    result = run("show-start", bad, folder=tmp_path)
    assert result.returncode == 2
    assert b"more work than" in result.stderr and b"Traceback" not in result.stderr


def numbers(world, settings=None):
    economy, chosen = economy_from_dict(world), Settings(settings or {})
    start = calculate_start(economy, chosen)
    assert start_report(economy, chosen, start)
    return numbers_of(start)


FIELDS = {
    "start_unemployment": 0.06,
    "professions.A.beginner_wage": 11,
    "professions.A.education": 13,
    "professions.A.skills": {"skill_1": 0.7, "skill_2": 0.3},
    "learning_ability": {"average": 0.6, "spread": 0.1},
    "groups.everybody.people": {"A": 510, "B": 490},
    "groups.everybody.alone": 0.1,
    "groups.everybody.children_in_total": 420,
    "groups.everybody.sorting": 0.6,
    "groups.everybody.tendency_to_spend": {"from": 0.4, "to": 0.7},
    "groups.everybody.close_to_the_edge": 0.2,
    "products.X.work": {"A": 0.31, "B": 0.1},
    "products.X.materials": {"Y": 0.12},
    "products.X.machines": 21,
    "products.X.necessity": 0.7,
    "products.X.normal": {"adult": 1.1, "child": 0.5},
    "products.X.first_margin": 0.13,
    "products.X.reaction_to_price": 1.2,
    "machines_are_made_of": "X",
    "government.taxes": {"wages": 0.22, "profits": 0.25, "purchases": 0.1, "income_from_assets": 0.2},
    "government.buys": {"X": 210, "Y": 200},
    "government.jobs": {"A": 50, "B": 49},
    "bank.jobs": {"A": 2, "B": 1},
    "ownership.concentration": 0.7,
}


def test_the_list_of_fields_is_complete():
    def places(model, path=""):
        for name, field in type(model).model_fields.items():
            yield f"{path}{field.alias or name}"

    economy = economy_from_dict(CORE)
    parts = {
        "": economy, "professions.A.": economy.professions["A"], "products.X.": economy.products["X"],
        "groups.everybody.": economy.groups["everybody"], "government.": economy.government,
        "bank.": economy.bank, "ownership.": economy.ownership,
    }  # fmt: skip
    found = {place for path, part in parts.items() for place in places(part, path)}
    found -= {"format", "skills", "professions", "groups", "products", "government", "bank", "ownership"}
    assert found == set(FIELDS)


@pytest.mark.parametrize("place", FIELDS)
def test_no_field_is_silently_ignored(place):
    moved = numbers(changed(CORE, (place, FIELDS[place]))) != pytest.approx(numbers(CORE), rel=1e-9)
    listed = place.split(".")[-1] in not_used_yet()
    assert moved != listed, "it must move a number or be listed, and not both"


@pytest.mark.parametrize("name", sorted(set(SETTINGS) - {"start_unemployment"}))
def test_no_setting_is_silently_ignored(name):
    setting = SETTINGS[name]
    up = setting.high > setting.value and name not in ("payout", "machine_wear")  # higher, firms would borrow
    other = (setting.value + (setting.high if up else setting.low)) / 2
    moved = numbers(CORE, {name: other}) != pytest.approx(numbers(CORE), rel=1e-9)
    assert moved != (name in not_used_yet()), "it must move a number or be listed, and not both"
