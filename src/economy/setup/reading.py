"""Reading the text files. Every problem is reported with its file and line."""

import re
from pathlib import Path
from typing import Any

import yaml

from economy.settings import IN_THE_ECONOMY_FILE, SETTINGS, Settings, explain_unknown
from economy.setup.description import Economy, Problem, Refused, dotted, economy_from_dict, number


class BadFile(ValueError):
    """A file that cannot be used. Its text is for the user."""


def read_economy(path: str | Path) -> Economy:
    data, lines, problems = _load(Path(path))
    if "settings" in data and "professions" not in data:
        raise BadFile(f"{path}: this looks like a settings file. Give it after --settings, and an economy file first")
    try:
        economy = economy_from_dict(data)
    except Refused as refused:
        problems += refused.problems
    if problems:
        raise BadFile(_message(Path(path), problems, lines))
    return economy


def read_settings(path: str | Path) -> Settings:
    """A file with `format: 1` and `settings: {quit_rate: 1.5%}`."""
    data, lines, problems = _load(Path(path))
    if "professions" in data and "settings" not in data:
        raise BadFile(f"{path}: this looks like an economy file. A settings file has the field settings:")
    chosen: dict[str, float] = {}
    if "format" not in data:
        problems.append((("format",), "is missing"))
    elif data["format"] != 1:
        problems.append((("format",), f"{data['format']!r} is not known; this program reads format 1"))
    for name in data:
        if name not in ("format", "settings"):
            hint = "; write it under settings:, with two spaces in front" if name in SETTINGS else ""
            problems.append(((name,), f"unknown field{hint}"))
    written = data.get("settings") or {}
    if not isinstance(written, dict):
        problems.append((("settings",), "a list of names with values is expected here"))
        written = {}
    for name, value in written.items():
        place = ("settings", name)
        if name == "start_unemployment":
            problems.append((place, IN_THE_ECONOMY_FILE))
        elif name not in SETTINGS:
            problems.append((place, explain_unknown(name)))
        else:
            setting = SETTINGS[name]
            try:
                chosen[name] = number(setting.low, setting.high, share=setting.is_share).func(value)
            except ValueError as error:
                problems.append((place, str(error)))
    if problems:
        raise BadFile(_message(Path(path), problems, lines))
    return Settings(chosen)


Lines = dict[tuple, int]
PLAIN_NUMBER = re.compile(r"[+-]?(0|[1-9]\d*)?(\.\d*)?([eE][+-]?\d+)?")


def _load(path: Path) -> tuple[dict, Lines, list[Problem]]:
    if path.is_dir():
        raise BadFile(f"{path}: this is a folder, not a file")
    try:
        text = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise BadFile(f"{path}: there is no such file") from None
    except (OSError, UnicodeDecodeError) as error:
        raise BadFile(f"{path}: cannot be read as a text file ({error})") from None
    lines: Lines = {}
    problems: list[Problem] = []
    try:
        node = yaml.compose(text, Loader=yaml.SafeLoader)
        data = _value(node, (), lines, problems) if node else None
    except yaml.MarkedYAMLError as error:
        mark = error.problem_mark or error.context_mark
        where = f", line {mark.line + 1}" if mark else ""
        raise BadFile(f"{path}{where}: this is not valid YAML: {error.problem}{_yaml_hint(error)}") from None
    except (yaml.YAMLError, ValueError) as error:
        raise BadFile(f"{path}: this is not valid YAML: {error}") from None
    if data is None:
        raise BadFile(f"{path}: the file is empty")
    if not isinstance(data, dict):
        raise BadFile(f"{path}, line 1: fields such as 'format: 1' are expected")
    return data, lines, problems


def _yaml_hint(error: yaml.MarkedYAMLError) -> str:
    if "'\\t'" in str(error.problem):
        return "; use spaces, not tabs"
    return ". If this line is right, look also at the line before"


def _value(node: yaml.Node, path: tuple, lines: Lines, problems: list[Problem]) -> Any:
    """The value of a YAML node. Names stay as they are written: `no` is a name and not false."""
    lines.setdefault(path, node.start_mark.line + 1)
    if isinstance(node, yaml.MappingNode):
        found: dict[str, Any] = {}
        for key, value in node.value:
            if not isinstance(key, yaml.ScalarNode):
                raise yaml.MarkedYAMLError(problem="a name is expected", problem_mark=key.start_mark)
            place = (*path, key.value)
            if key.value in found:
                problems.append((place, f"is written twice, the second time in line {key.start_mark.line + 1}"))
                continue
            lines[place] = key.start_mark.line + 1
            found[key.value] = _value(value, place, lines, problems)
        return found
    if isinstance(node, yaml.SequenceNode):
        return [_value(item, (*path, i), lines, problems) for i, item in enumerate(node.value)]
    value = yaml.SafeLoader("").construct_object(node)
    # A name such as `no` stays a name. And YAML reads 0500 as 320 and 1:30 as 90: such numbers stay text, so that they
    # are refused with a hint.
    odd_number = isinstance(value, int | float) and not PLAIN_NUMBER.fullmatch(node.value)
    return node.value if isinstance(value, bool) or odd_number else value


def _message(path: Path, problems: list[Problem], lines: Lines) -> str:
    def line(place: tuple) -> int:
        while place and place not in lines:
            place = place[:-1]
        return lines.get(place, 1)

    ordered = sorted(problems, key=lambda p: line(p[0]))
    return "\n".join(f"{path}, line {line(place)}: {dotted(place)}: {text}" for place, text in ordered)
