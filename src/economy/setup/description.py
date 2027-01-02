"""What a user may write in an economy file (docs/input_model.md), as far as it is available now."""

import difflib
import re
from collections.abc import Iterator
from typing import Annotated, Any, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, ValidationError, model_validator

from economy.ledger import SECTORS
from economy.settings import SETTINGS

Path = tuple[str | int, ...]
Problem = tuple[Path, str]

NOT_YET = {
    "outside_world", "population", "public_services", "library", "payments", "not_looking", "owns", "children",
    "partner_inside_group", "years", "base_rate", "moves", "government_share_of_needs", "bought_by",
}  # fmt: skip


class Refused(ValueError):
    """A description with problems, each with its place."""

    def __init__(self, problems: list[Problem]):
        self.problems = problems
        super().__init__("\n".join(f"{dotted(path)}: {text}" for path, text in problems))


def dotted(path: Path) -> str:
    return ".".join(map(str, path)) or "the file"


def _written_oddly(text: str) -> str:
    """Why this text is not a number, and what to write."""
    if re.fullmatch(r"\d{1,3}(,\d{3})+", text):
        return f"{text!r} has a comma; write {text.replace(',', '')}"
    if re.fullmatch(r"\d+,\d+", text):
        return f"{text!r} has a comma; write a point: {text.replace(',', '.')}"
    if re.fullmatch(r"\d+(\.\d*)?([eE][+-]?\d+)?|[\d_]+", text):
        return f"{text!r} is not read as a number here; write {float(text.replace('_', '')):.15g}"
    return f"{text!r} is not a number"


def number(
    low: float, high: float | None = None, *, share: bool = False, whole: bool = False, above: bool = False
) -> BeforeValidator:
    limits = f"from {low:g} to {high:g}" if high is not None else f"{low:g} or more"
    if share and (low, high) != (0, 1):
        limits += f" ({low * 100:g}% to {high * 100:g}%)"

    def read(value: Any) -> float | int:
        if isinstance(value, dict):
            raise ValueError("a guess, a trend or a table over time is not available yet; write one number")
        if share and isinstance(value, str) and value.strip().endswith("%"):
            try:
                value = float(value.strip()[:-1]) / 100
            except ValueError:
                raise ValueError(f"{value!r} is not a number with %") from None
        if isinstance(value, str):
            raise ValueError(_written_oddly(value.strip()))
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise ValueError("a number is missing" if value is None else f"{value!r} is not a number")
        if above and value == low:
            raise ValueError(f"{value:g} is not allowed; it must be above {low:g}")
        if not low <= value <= (float("inf") if high is None else high) or value == float("inf"):
            near = [(f"{value:g}%", value / 100), (f"{value / 10:g}", value / 10)] if share and value > 1 else []
            allowed = [text for text, meant in near if low <= meant <= high]
            hint = f". Did you mean {' or '.join(allowed)}?" if allowed else ""
            raise ValueError(f"{value:g} is not allowed; it must be {limits}{hint}")
        if whole and value != int(value):
            raise ValueError(f"{value:g} must be a whole number")
        return int(value) if whole else value

    return BeforeValidator(read)


Share = Annotated[float, number(0, 1, share=True)]
Amount = Annotated[float, number(0)]
Count = Annotated[int, number(0, whole=True)]
_unemployment = SETTINGS["start_unemployment"]


class Part(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, populate_by_name=True)


class Skill(Part):
    pass


class Profession(Part):
    beginner_wage: Annotated[float, number(0, above=True)]
    education: Amount
    skills: dict[str, Share]


class AverageAndSpread(Part):
    average: Share
    spread: Share


class FromTo(Part):
    low: Share = Field(alias="from")
    high: Share = Field(alias="to")

    @model_validator(mode="after")
    def in_order(self) -> "FromTo":
        if self.low > self.high:
            raise ValueError("'from' is larger than 'to'")
        return self

    @property
    def average(self) -> float:
        return (self.low + self.high) / 2


class Group(Part):
    people: dict[str, Count]
    alone: Share
    children_in_total: Count
    sorting: Share
    tendency_to_spend: FromTo
    close_to_the_edge: Share


class Normal(Part):
    adult: Amount
    child: Amount


class Product(Part):
    work: dict[str, Amount]
    materials: dict[str, Amount] = {}
    machines: Amount
    necessity: Share
    normal: Normal
    first_margin: Share
    reaction_to_price: Amount


class Taxes(Part):
    wages: Share
    profits: Share
    purchases: Share
    income_from_assets: Share


class Government(Part):
    taxes: Taxes
    buys: dict[str, Amount]
    jobs: dict[str, Count]


class Bank(Part):
    jobs: dict[str, Count]


class Ownership(Part):
    concentration: Share


class Economy(Part):
    format: Literal[1]
    start_unemployment: Annotated[float, number(_unemployment.low, _unemployment.high, share=True)] = (
        _unemployment.value
    )
    skills: dict[str, Skill]
    professions: dict[str, Profession]
    learning_ability: AverageAndSpread
    groups: dict[str, Group]
    products: dict[str, Product]
    machines_are_made_of: str
    government: Government
    bank: Bank
    ownership: Ownership

    @property
    def everybody(self) -> Group:
        """The one group there is, until several are available."""
        return next(iter(self.groups.values()))


def economy_from_dict(data: Any) -> Economy:
    """Check a description as a whole. Raises Refused with every problem that was found."""
    if not isinstance(data, dict):
        raise Refused([((), "fields such as 'format: 1' are expected here")])
    problems = list(_wrong_names(data))
    try:
        economy = Economy.model_validate(data)
    except ValidationError as error:
        problems += [_in_words(e) for e in error.errors()]
    if problems:
        raise Refused(problems)
    return economy


def _all_fields() -> set[str]:
    return {field.alias or name for part in Part.__subclasses__() for name, field in part.model_fields.items()}


def _in_words(error: Any) -> Problem:
    path, kind, found = error["loc"], error["type"], error["input"]
    name = str(path[-1]) if path else ""
    if kind == "missing":
        return path, "is missing"
    if kind == "extra_forbidden":
        if name in NOT_YET:
            return path, "is not available yet"
        if name in _all_fields():
            return path, "this field is not available here"
        near = difflib.get_close_matches(name, sorted(_all_fields()), n=1)
        return path, "unknown field" + (f"; did you mean {near[0]}?" if near else "") + _hint(name)
    if kind == "literal_error":
        return path, f"{found!r} is not known; this program reads format 1"
    if kind in ("dict_type", "model_type", "model_attributes_type"):
        return path, "a list of names with values is expected here, such as {A: 1, B: 2}"
    return path, error["msg"].removeprefix("Value error, ") + _hint(name)


def _hint(name: str) -> str:
    if ":" in name:
        return ". Is a space missing after the colon?"
    return ". Is there a comma inside a number? Write 1000 or 1.5" if name.isdigit() else ""


def _wrong_names(data: dict) -> Iterator[Problem]:
    """Names that are used but not described. Reads the raw data, so that it also works beside other problems."""

    def part(*path: str) -> dict:
        place: Any = data
        for name in path:
            place = place.get(name) if isinstance(place, dict) else None
        return place if isinstance(place, dict) else {}

    def check(path: Path, known: dict, what: str) -> Iterator[Problem]:
        for name in part(*path):
            if name not in known:
                yield (*path, name), _unknown(name, known, what)

    skills, professions, products, groups = (part(n) for n in ("skills", "professions", "products", "groups"))
    for kind, names in (("profession", professions), ("product", products), ("group", groups)):
        if not names and f"{kind}s" in data:
            yield (f"{kind}s",), f"at least one {kind} is needed"
    for name in professions:
        yield from check(("professions", name, "skills"), skills, "skill")
    for name in list(groups)[1:]:
        yield ("groups", name), "more than one group is not available yet"
    for name in groups:
        yield from check(("groups", name, "people"), professions, "profession")
        missing = [p for p in professions if p not in part("groups", name, "people")]
        if missing and part("groups", name, "people"):
            yield ("groups", name, "people"), f"the number of people is missing for: {', '.join(missing)}"
    for kind, names in (("professions", professions), ("products", products)):
        for name in names:
            if not name.strip() or name.strip().lower() in SECTORS:
                yield (kind, name), f"{name!r} is empty, or a word that the model uses itself; choose another name"
    for name in products:
        yield from check(("products", name, "work"), professions, "profession")
        yield from check(("products", name, "materials"), products, "product")
    yield from check(("government", "buys"), products, "product")
    yield from check(("government", "jobs"), professions, "profession")
    yield from check(("bank", "jobs"), professions, "profession")
    maker = data.get("machines_are_made_of")
    if isinstance(maker, str) and maker not in products:
        yield ("machines_are_made_of",), _unknown(maker, products, "product")


def _unknown(name: str, known: dict, what: str) -> str:
    near = difflib.get_close_matches(str(name), [str(k) for k in known], n=1)
    hint = f"; did you mean {near[0]}?" if near else f"; the file describes: {', '.join(map(str, known))}"
    return f"unknown {what} {str(name)!r}{hint}{_hint(str(name))}"
