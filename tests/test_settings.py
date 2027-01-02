"""The settings are those of the spec, chapter 1.14, read from the document itself (REQ-7)."""

import re
from pathlib import Path

import pytest

from economy.settings import NOT_YET, SETTINGS, Settings

SPEC = Path(__file__).parents[1] / "docs" / "spec.md"


def table_of_the_spec():
    text = SPEC.read_text(encoding="utf-8")
    chapter = text[text.index("### 1.14 Settings") : text.index("**Numbers written inside the rules.**")]
    rows = re.findall(r"^\| `<([A-Z ]+)>` \| ([^|]*) \| ([^|]*) \| ([^|]*) \|", chapter, re.MULTILINE)
    assert len(rows) > 60
    return {name.lower().replace(" ", "_"): (unit, value.strip(), limits.strip()) for name, unit, value, limits in rows}


def test_every_setting_of_the_spec_is_known():
    assert set(SETTINGS) | set(NOT_YET) == set(table_of_the_spec())
    assert not set(SETTINGS) & set(NOT_YET)


@pytest.mark.parametrize("name", sorted(SETTINGS))
def test_value_and_range_are_those_of_the_spec(name):
    _, value, limits = table_of_the_spec()[name]
    low, high = (float(part) for part in limits.split("-"))
    setting = SETTINGS[name]
    assert (setting.value, setting.low, setting.high) == (float(value.split()[0]), low, high)
    assert setting.unit == table_of_the_spec()[name][0].replace("**", "").strip()
    assert setting.source


def test_outside_its_range_or_unknown():
    with pytest.raises(ValueError, match="0.01 to 0.02"):
        Settings({"quit_rate": 0.5})
    with pytest.raises(ValueError, match="0.01 to 0.02"):
        Settings({"quit_rate": 0.001})
    with pytest.raises(ValueError, match="economy file"):
        Settings({"start_unemployment": 0.06})
    with pytest.raises(KeyError, match="quit_rat"):
        Settings({"quit_rat": 0.015})
