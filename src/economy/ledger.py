"""The only place where money and things move (REQ-97, 186; data model, section 5).

Money is in whole units of 1/10,000 and things are in whole units of 1/1,000. Each payment has two sides and a reason
from one fixed list. Members are numbers, so that a run with many people stays fast.
"""

import math
from dataclasses import dataclass

MONEY = 10_000
THINGS = 1_000

Item = tuple[str, str]  # ("stock", "X"), ("materials", "X") or ("machines", "X")

SECTORS = _H, _F, _B, _G = "households", "firms", "bank", "government"


@dataclass(frozen=True)
class Reason:
    row: str  # how the row of the data model, section 5, begins
    payers: frozenset[str]
    receivers: frozenset[str]
    owed: str | None = None  # lending also changes what is owed: in the account "loans" or "debt"

    @property
    def is_payment(self) -> bool:
        return self.owed is None


def _reason(row: str, payers: tuple, receivers: tuple, **more) -> Reason:
    return Reason(row, frozenset(payers), frozenset(receivers), **more)


REASONS: dict[str, Reason] = {
    "wages": _reason("Wages", (_F, _B, _G), (_H,)),
    "tax on wages": _reason("Tax on wages", (_H,), (_G,)),
    "unemployment benefit": _reason("Transfers to households", (_G,), (_H,)),
    "child allowance": _reason("Transfers to households", (_G,), (_H,)),
    "income support": _reason("Transfers to households", (_G,), (_H,)),
    "interest on deposits": _reason("Interest on deposits", (_B,), (_H, _F)),
    "interest on government debt": _reason("Interest on government debt", (_G,), (_B,)),
    "interest on loans": _reason("Interest on loans", (_F,), (_B,)),
    "purchases by households": _reason("Purchases by households", (_H,), (_F,)),
    "tax on purchases": _reason("Tax on purchases", (_H,), (_G,)),
    "purchases by the government": _reason("Purchases by the government", (_G,), (_F,)),
    "tax on profits": _reason("Tax on profits", (_F, _B), (_G,)),
    "dividends": _reason("Dividends", (_F, _B), (_H,)),
    "tax on income from assets": _reason("Tax on income from assets", (_H,), (_G,)),
    # These two also from a firm to itself: who makes machines needs machines.
    "materials": _reason("Materials bought by firms", (_F,), (_F,)),
    "machines": _reason("Machines", (_F,), (_F,)),
    "new loan": _reason("New loans and repayments", (_B,), (_F,), owed="loans"),
    "loan repaid": _reason("New loans and repayments", (_F,), (_B,), owed="loans"),
    "government debt sold": _reason("Government debt sold or repaid", (_B,), (_G,), owed="debt"),
    "government debt repaid": _reason("Government debt sold or repaid", (_G,), (_B,), owed="debt"),
}
_IN, _OUT = ("made", "bought"), ("sold", "used", "worn")


class LedgerError(RuntimeError):
    """Something that cannot happen was tried, or something moved without the ledger."""


class NotEnough(LedgerError):
    """A wallet has too little. The rules should have seen to it before."""


def nearest(units: float) -> int:
    """The only rounding in the model: to the nearest whole unit, and a half goes away from 0 (REQ-97)."""
    return math.floor(units + 0.5) if units >= 0 else -math.floor(0.5 - units)


def in_units(amount: float, scale: int = MONEY) -> int:
    return nearest(amount * scale)


def average_cost(value: int, amount: int, of: int) -> int:
    """What some of the things are worth, when all of them are worth this value."""
    return (2 * value * amount + of) // (2 * of) if of else 0


def split(amount: int, weights: list[float]) -> list[int]:
    """Parts that add up exactly: rounded down, then one unit each to the largest fractions (REQ-97)."""
    total = sum(weights)
    if total <= 0:
        raise ValueError("nobody to divide it among")
    exact = [amount * w / total for w in weights]
    parts = [math.floor(e) for e in exact]
    by_fraction = sorted(range(len(parts)), key=lambda i: (parts[i] - exact[i], i))
    for i in by_fraction[: amount - sum(parts)]:
        parts[i] += 1
    return parts


class Ledger:
    """Who has what in the wallet, who owes, and every thing that firms own.

    The wallet of the bank is minus all deposits, and the government has one only inside a month. So each of the
    three accounts of money adds up to 0 over all members, always.
    """

    def __init__(self, members: list[tuple[str, str]], *, wallets: list[int], loans: list[int], debt: list[int]):
        self.sectors = [sector for sector, _ in members]
        self.names = [name or sector for sector, name in members]
        self.wallets, self.loans, self.debt = list(wallets), list(loans), list(debt)
        self.things: dict[tuple[int, Item], list[int]] = {}  # amount, value in money
        self.bank, self.government = self.sectors.index(_B), self.sectors.index(_G)
        self.begin_month()

    def begin_month(self) -> None:
        self.entries: list[tuple[int, str, int, int, int]] = []  # step, reason, payer, receiver, amount
        self.thing_entries: list[tuple[str, int, Item, int, int]] = []  # reason, owner, item, amount, value
        self.step = 0
        self.opening = (list(self.wallets), list(self.loans), list(self.debt))
        self.opening_things = {key: tuple(pair) for key, pair in self.things.items()}
        self._forget_checks()

    def _forget_checks(self) -> None:
        """What the entries explain is the opening, until the entries are read."""
        self._explained = dict(zip(("wallets", "loans", "debt"), map(list, self.opening), strict=True))
        self._explained_things = {key: list(pair) for key, pair in self.opening_things.items()}
        self._checked = self._checked_things = 0

    # Money

    def pay(self, reason: str, payer: int, receiver: int, amount: int) -> None:
        rule = REASONS.get(reason)
        if rule is None:
            raise LedgerError(f"unknown reason {reason!r}")
        if not rule.is_payment:
            raise LedgerError(f"{reason!r} is not a payment: it also changes what is owed")
        self._move(rule, reason, payer, receiver, amount)

    def lend(self, firm: int, amount: int) -> None:
        self._move(REASONS["new loan"], "new loan", self.bank, firm, amount)
        self._owe(self.loans, firm, amount)

    def repay(self, firm: int, amount: int) -> None:
        if amount > -self.loans[firm]:
            raise LedgerError(f"{self.name(firm)} owes only {_money(-self.loans[firm])}, and repays {_money(amount)}")
        self._move(REASONS["loan repaid"], "loan repaid", firm, self.bank, amount)
        self._owe(self.loans, firm, -amount)

    def government_borrows(self, amount: int) -> None:
        """The bank buys government debt; with a minus the government pays it back."""
        if amount >= 0:
            self._move(REASONS["government debt sold"], "government debt sold", self.bank, self.government, amount)
        else:
            reason = "government debt repaid"
            self._move(REASONS[reason], reason, self.government, self.bank, -amount)
        self._owe(self.debt, self.government, amount)

    def _owe(self, account: list[int], borrower: int, amount: int) -> None:
        account[borrower] -= amount
        account[self.bank] += amount

    def _move(self, rule: Reason, reason: str, payer: int, receiver: int, amount: int) -> None:
        _whole(amount, reason)
        if self.sectors[payer] not in rule.payers:
            raise LedgerError(f"{reason!r}: {self.name(payer)} cannot pay this")
        if self.sectors[receiver] not in rule.receivers:
            raise LedgerError(f"{reason!r}: {self.name(receiver)} cannot receive this")
        if self.wallets[payer] < amount and payer != receiver and self.sectors[payer] not in (_B, _G):
            raise NotEnough(
                f"{reason!r}: {self.name(payer)} has only {_money(self.wallets[payer])} and has to pay {_money(amount)}"
            )
        self.wallets[payer] -= amount
        self.wallets[receiver] += amount
        self.entries.append((self.step, reason, payer, receiver, amount))

    # Things

    def put(self, reason: str, owner: int, item: Item, amount: int, value: int) -> None:
        if reason not in _IN:
            raise LedgerError(f"unknown reason {reason!r} for things that arrive")
        _whole(amount, reason)
        _whole(value, reason)
        pair = self.things.setdefault((owner, item), [0, 0])
        pair[0] += amount
        pair[1] += value
        self.thing_entries.append((reason, owner, item, amount, value))

    def take(self, reason: str, owner: int, item: Item, amount: int, value: int | None = None) -> int:
        """Things leave at average cost, if no value is given. Returns their value."""
        if reason not in _OUT:
            raise LedgerError(f"unknown reason {reason!r} for things that leave")
        _whole(amount, reason)
        pair = self.things.get((owner, item), [0, 0])
        if amount > pair[0]:
            raise LedgerError(
                f"{item[0]} of {item[1]}: {self.name(owner)} has only {pair[0] / THINGS:.3f}, and "
                f"{amount / THINGS:.3f} are to be {reason}"
            )
        if value is None:
            value = average_cost(pair[1], amount, pair[0])
        _whole(value, reason)
        if value > pair[1] or (amount == pair[0] and value != pair[1] and amount):
            raise LedgerError(
                f"{item[0]} of {item[1]}: {self.name(owner)} has a value of {_money(pair[1])}, and {_money(value)} "
                f"is to be {reason}"
            )
        pair[0] -= amount
        pair[1] -= value
        self.thing_entries.append((reason, owner, item, amount, value))
        return value

    # The check

    def check(self, *, from_the_start: bool = False) -> None:
        """Opening + entries = now, for everybody; and each account adds up to 0 (REQ-70, 71).

        It reads only the entries since the last check, which is fast. From the start of the month it reads all.
        """
        if from_the_start:
            self._forget_checks()
        for name, now in (("wallets", self.wallets), ("loans", self.loans), ("debt", self.debt)):
            if sum(now):
                raise LedgerError(f"the {name} of all together should come to 0, and come to {_money(sum(now))}")
        explained = self._explained
        wallets = explained["wallets"]
        for _, reason, payer, receiver, amount in self.entries[self._checked :]:
            wallets[payer] -= amount
            wallets[receiver] += amount
            if account := REASONS[reason].owed:
                explained[account][payer] += amount
                explained[account][receiver] -= amount
        self._checked = len(self.entries)
        for name, now in (("wallets", self.wallets), ("loans", self.loans), ("debt", self.debt)):
            if explained[name] != now:
                i = next(i for i, n in enumerate(now) if n != explained[name][i])
                extra = _money(now[i] - explained[name][i])
                raise LedgerError(f"{name}: {self.name(i)} has {extra} that no payment explains")
        things = self._explained_things
        for reason, owner, item, amount, value in self.thing_entries[self._checked_things :]:
            pair = things.setdefault((owner, item), [0, 0])
            sign = 1 if reason in _IN else -1
            pair[0] += sign * amount
            pair[1] += sign * value
        self._checked_things = len(self.thing_entries)
        if things != self.things:
            owner, item = next(key for key in {**things, **self.things} if things.get(key) != self.things.get(key))
            raise LedgerError(f"{item[0]} of {item[1]}: {self.name(owner)} has an amount that nothing explains")

    def name(self, member: int) -> str:
        return f"firm {self.names[member]}" if self.sectors[member] == _F else self.names[member]


def _whole(amount: int, reason: str) -> None:
    if type(amount) is not int:
        raise LedgerError(f"{reason!r}: {amount!r} is not a whole number of units")
    if amount < 0:
        raise LedgerError(f"{reason!r}: {amount} is below 0")


def _money(units: int) -> str:
    return f"{units / MONEY:,.4f}"
