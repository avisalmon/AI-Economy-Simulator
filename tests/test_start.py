"""The calculated start: docs/core.md section 3, and economies in which nothing is equal (REQ-180)."""

import math

import pytest

from economy.behaviour import extras_when_people_aim_at_savings, extras_when_savings_follow_surplus
from economy.settings import Settings
from economy.setup.description import economy_from_dict
from economy.setup.start import StartRefused, adverts_needed, calculate_start
from worlds import CORE, THREE, UNEQUAL, UNEQUAL_PURCHASES, UNEQUAL_SETTINGS, changed


def start_of(world, **settings):
    return calculate_start(economy_from_dict(world), Settings(settings))


@pytest.fixture(scope="module")
def core():
    return start_of(CORE)


def printed(value, digits):
    """Equal to the last printed digit: half a unit of it, with room for a tie."""
    return pytest.approx(value, rel=0, abs=0.5 * 10**-digits + 1e-6 * 10**-digits)


# Each line is a number printed in docs/core.md, section 3, with its number of digits.
SECTION_3 = [
    ("people with a job, A", lambda s: s.employed["A"], 475, 0),
    ("people with a job, B", lambda s: s.employed["B"], 475, 0),
    ("average level", lambda s: s.average_level, 1.5, 1),
    ("average wage, A", lambda s: s.average_wage["A"], 15, 0),
    ("scale of the recipes, A", lambda s: s.recipe_scale["A"], 1.0524, 4),
    ("scale of the recipes, B", lambda s: s.recipe_scale["B"], 0.9526, 4),
    ("scale of the tax rates", lambda s: s.tax_scale, 0.9905, 4),
    ("tax on wages", lambda s: s.tax_rates["wages"], 0.1981, 4),
    ("tax on profits", lambda s: s.tax_rates["profits"], 0.2476, 4),
    ("tax on purchases", lambda s: s.tax_rates["purchases"], 0.0990, 4),
    ("tax on income from assets", lambda s: s.tax_rates["income_from_assets"], 0.1981, 4),
    ("made, X", lambda s: s.made["X"], 1435.10, 2),
    ("made, Y", lambda s: s.made["Y"], 1752.40, 2),
    ("cost, X", lambda s: s.cost["X"], 5.1586, 4),
    ("cost, Y", lambda s: s.cost["Y"], 4.4596, 4),
    ("price, X", lambda s: s.price["X"], 5.7777, 4),
    ("price, Y", lambda s: s.price["Y"], 4.9947, 4),
    ("jobs in X, A", lambda s: s.firm_jobs["X"]["A"], 302.05, 2),
    ("jobs in X, B", lambda s: s.firm_jobs["X"]["B"], 91.14, 2),
    ("jobs in Y, A", lambda s: s.firm_jobs["Y"]["A"], 122.95, 2),
    ("jobs in Y, B", lambda s: s.firm_jobs["Y"]["B"], 333.86, 2),
    ("leave each month", lambda s: s.leavers["A"], 7.125, 3),
    ("advertised", lambda s: s.advertised["A"], 7.499, 3),
    ("tightness", lambda s: s.tightness["A"], 0.1892, 4),
    ("share filled", lambda s: s.share_filled["A"], 0.9502, 4),
    ("use of Y, households", lambda s: s.uses["Y"]["households"], 1058.27, 2),
    ("use of Y, materials", lambda s: s.uses["Y"]["materials"], 143.51, 2),
    ("use of Y, machines", lambda s: s.uses["Y"]["machines"], 350.63, 2),
    ("use of Y, government", lambda s: s.uses["Y"]["government"], 200, 0),
    ("deposits of households", lambda s: s.balance["deposits"]["households"], 120713.7, 1),
    ("deposits of firms", lambda s: s.balance["deposits"]["firms"], 16059.2, 1),
    ("deposits owed by the bank", lambda s: s.balance["deposits"]["bank"], -136772.8, 1),
    ("loans of firms", lambda s: s.balance["loans"]["firms"], -35025.4, 1),
    ("loans given by the bank", lambda s: s.balance["loans"]["bank"], 35025.4, 1),
    ("government debt held by the bank", lambda s: s.balance["government_debt"]["bank"], 105950.5, 1),
    ("government debt", lambda s: s.balance["government_debt"]["government"], -105950.5, 1),
    ("the bank's own capital", lambda s: s.bank_capital, 4203.0, 1),
    ("machines", lambda s: s.real_things["machines"], 350253.6, 1),
    ("goods in stock", lambda s: s.real_things["goods in stock"], 7609.0, 1),
    ("materials in hand", lambda s: s.real_things["materials in hand"], 788.5, 1),
    # Sections 4 and 5 give two more numbers of the quiet start.
    ("income of all households", lambda s: s.household_income, 13652.1, 1),
    ("needs of all households", lambda s: s.household_needs, 7676.9, 1),
]


@pytest.mark.parametrize(("name", "read", "value", "digits"), SECTION_3, ids=[row[0] for row in SECTION_3])
def test_number_of_the_core_example(core, name, read, value, digits):
    assert read(core) == printed(value, digits)


@pytest.mark.parametrize("world", [CORE, UNEQUAL, UNEQUAL_PURCHASES, THREE])
def test_what_is_owed_is_owned(world):
    for row in start_of(world).balance.values():
        assert sum(row.values()) == pytest.approx(0, abs=1e-6)


def test_price_of_x_by_hand(core):
    # Printed numbers only: work of A and B, materials, wear of machines and spare machines, margin.
    cost = 0.3 * 1.0524 * 10 + 0.1 * 0.9526 * 10 + 0.1 * 4.9947 + 20 * 1.1 * 0.005 * 4.9947
    assert core.cost["X"] == pytest.approx(cost, abs=2e-4)
    assert core.price["X"] == pytest.approx(cost * 1.12, abs=2e-4)


def test_unequal_economy_against_two_other_programs():
    # Two reviewers wrote a solver each, from the written rules; they agree to 2e-10 (docs/sprints/E1-S1.md).
    s = start_of(UNEQUAL, **UNEQUAL_SETTINGS)
    found = {
        "scale A": s.recipe_scale["A"], "scale B": s.recipe_scale["B"], "tax scale": s.tax_scale,
        "made X": s.made["X"], "made Y": s.made["Y"], "price X": s.price["X"], "price Y": s.price["Y"],
        "deposits": s.balance["deposits"]["households"], "cash": s.balance["deposits"]["firms"],
        "loans": s.balance["loans"]["bank"], "debt": s.balance["government_debt"]["bank"], "capital": s.bank_capital,
    }  # fmt: skip
    expected = {
        "scale A": 1.25450246, "scale B": 0.77167752, "tax scale": 0.82967678,
        "made X": 1434.289077, "made Y": 1783.210923, "price X": 8.63333644, "price Y": 4.64538469,
        "deposits": 106390.1347, "cash": 20112.8274, "loans": 35655.4271, "debt": 95126.1862, "capital": 4278.6512,
    }  # fmt: skip
    assert found == pytest.approx(expected, rel=2e-8)


def test_unequal_purchases_against_another_program():
    # One reviewer's solver only. Y needs X here, and the government buys unequal amounts.
    s = start_of(UNEQUAL_PURCHASES)
    found = [s.recipe_scale["A"], s.recipe_scale["B"], s.tax_scale, s.made["X"], s.made["Y"], s.price["X"],
             s.price["Y"], s.uses["X"]["households"], s.uses["Y"]["households"], s.advertised["B"],
             s.balance["government_debt"]["bank"], s.real_things["materials in hand"]]  # fmt: skip
    expected = [1.13178263, 0.87581452, 0.93306643, 1365.103513, 1537.396486, 6.99190427,
                7.72039728, 1088.233689, 847.054328, 5.99902665,
                96966.3487, 1750.518657]  # fmt: skip
    assert found == pytest.approx(expected, rel=1e-7)


@pytest.mark.parametrize(
    ("world", "chosen"),
    [(CORE, {}), (UNEQUAL, UNEQUAL_SETTINGS), (UNEQUAL_PURCHASES, {}), (THREE, {})],
    ids=["core", "unequal", "unequal purchases", "three of each"],
)
def test_the_start_is_a_resting_point(world, chosen):
    """One month is built here from prices, quantities and rates only, not from the program's totals."""
    s = start_of(world, **chosen)
    settings = Settings(chosen)
    professions, products = world["professions"], world["products"]
    people = world["groups"]["everybody"]["people"]
    wage = {p: professions[p]["beginner_wage"] * 1.5 for p in professions}
    outside = {
        who: {p: world[who]["jobs"].get(p, 0) for p in professions} for who in ("government", "bank")
    }

    # Work: everybody who has a job at a firm is needed there, and nobody else.
    need = {p: sum(products[g]["work"].get(p, 0) * s.made[g] for g in products) for p in professions}
    for p in professions:
        available = (people[p] * 0.95 - outside["government"][p] - outside["bank"][p]) * 1.5
        assert need[p] * s.recipe_scale[p] == pytest.approx(available, rel=1e-9)
    assert sum(need[p] * s.recipe_scale[p] for p in need) / sum(need.values()) == pytest.approx(1, rel=1e-9)

    # Things: what is made is used.
    maker = world["machines_are_made_of"]
    wear = {g: products[g]["machines"] * 1.1 * 0.005 * s.made[g] for g in products}
    for g in products:
        materials = sum(products[h]["materials"].get(g, 0) * s.made[h] for h in products)
        used = s.uses[g]["households"] + world["government"]["buys"][g] + materials
        assert used + (sum(wear.values()) if g == maker else 0) == pytest.approx(s.made[g], rel=1e-9)

    # Money: each sector receives what it pays.
    base, tax = 0.02, s.tax_rates
    month = {
        "deposits": (base - settings["deposit_spread"]) / 12,
        "loans": (base + settings["loan_spread"]) / 12,
        "debt": base / 12,
    }
    deposits, loans = s.balance["deposits"], s.balance["loans"]["bank"]
    firm_wages = sum(s.firm_jobs[g][p] * wage[p] for g in products for p in professions)
    bank_wages = sum(outside["bank"][p] * wage[p] for p in professions)
    public_wages = sum(outside["government"][p] * wage[p] for p in professions)
    benefit = sum(settings["unemployment_benefit"] * wage[p] * 0.05 * people[p] for p in professions)
    child_needs = sum(products[g]["necessity"] * products[g]["normal"]["child"] * s.price[g] for g in products)
    allowance = settings["child_allowance"] * child_needs * (1 + tax["purchases"]) * 400
    bought = sum(s.uses[g]["households"] * s.price[g] for g in products)
    government_bought = sum(world["government"]["buys"][g] * s.price[g] for g in products)
    firm_profit = (
        sum((s.price[g] - s.cost[g]) * s.made[g] for g in products)
        + month["deposits"] * deposits["firms"]
        - month["loans"] * loans
    )
    debt_interest = month["debt"] * s.balance["government_debt"]["bank"]
    bank_profit = month["loans"] * loans + debt_interest + month["deposits"] * deposits["bank"] - bank_wages
    dividends = (firm_profit + bank_profit) * (1 - tax["profits"])
    asset_income = dividends + month["deposits"] * deposits["households"]
    wages = firm_wages + bank_wages + public_wages
    taxes = (
        tax["wages"] * wages + tax["profits"] * (firm_profit + bank_profit)
        + tax["purchases"] * bought + tax["income_from_assets"] * asset_income
    )  # fmt: skip

    households = (
        wages * (1 - tax["wages"]) + benefit + allowance + asset_income * (1 - tax["income_from_assets"])
        - bought * (1 + tax["purchases"])
    )  # fmt: skip
    government = taxes - public_wages - benefit - allowance - government_bought - debt_interest
    firms = (
        bought + government_bought - firm_wages + month["deposits"] * deposits["firms"] - month["loans"] * loans
        - firm_profit
    )  # fmt: skip
    for sector in (households, government, firms):
        assert sector == pytest.approx(0, abs=1e-6)


def test_settings_act_as_their_rules_say():
    """Each setting away from its first value, and the parts of the start recalculated here by hand."""
    chosen = {"bank_minimum": 0.1, "bank_target": 0.02, "cash_buffer": 2, "payout": 0.5, "loan_share": 0.05,
              "spare": 0.2, "machine_wear": 0.008, "wanted_stock": 0.8}  # fmt: skip
    s, products = start_of(UNEQUAL, **chosen), UNEQUAL["products"]
    machines = {g: products[g]["machines"] * 1.2 * s.made[g] for g in products}
    assert s.uses["Y"]["machines"] == pytest.approx(0.008 * sum(machines.values()))
    assert s.real_things["machines"] == pytest.approx(sum(machines.values()) * s.price["Y"])
    assert s.real_things["materials in hand"] == pytest.approx(1.2 * s.uses["Y"]["materials"] * s.price["Y"])
    assert s.real_things["goods in stock"] == pytest.approx(0.8 * sum(s.cost[g] * s.made[g] for g in products))
    assert s.bank_capital == pytest.approx(0.12 * s.balance["loans"]["bank"])
    for g, firm in s.firms.items():
        wages = sum(s.firm_jobs[g][p] * s.average_wage[p] for p in "AB")
        materials = products[g]["materials"].get("Y", 0) * s.made[g] * s.price["Y"]
        loans = 0.05 * machines[g] * s.price["Y"]
        profit = (s.price[g] - s.cost[g]) * s.made[g] + 0.01 / 12 * firm["cash"] - 0.04 / 12 * loans
        assert firm["loans"] == pytest.approx(loans)
        assert firm["machines"] == pytest.approx(machines[g] * s.price["Y"])
        assert firm["goods in stock"] == pytest.approx(0.8 * s.cost[g] * s.made[g])
        assert firm["materials in hand"] == pytest.approx(1.2 * materials)
        assert firm["profit"] == pytest.approx(profit)
        # Cash after the payout: two months of costs, and so much that all the profit after tax is paid out.
        assert firm["cash"] == pytest.approx(
            2 * (wages + materials) + (0.5 / 0.1 - 1) * (1 - s.tax_rates["profits"]) * profit
        )
    assert s.balance["deposits"]["firms"] == pytest.approx(sum(firm["cash"] for firm in s.firms.values()))


def test_interest_on_deposits_is_never_negative():
    low, zero = (start_of(CORE, base_rate=0.01, deposit_spread=d) for d in (0.03, 0.01))
    assert low.household_income == pytest.approx(zero.household_income, rel=1e-12)


def test_order_in_the_file_changes_nothing():
    def turned(world):
        return {k: turned(v) for k, v in reversed(world.items())} if isinstance(world, dict) else world

    one, two = start_of(THREE), start_of(turned(THREE))
    for name in ("recipe_scale", "price", "made", "tightness"):
        assert getattr(two, name) == pytest.approx(getattr(one, name), rel=1e-9)
    assert two.tax_scale == pytest.approx(one.tax_scale, rel=1e-9)
    assert two.balance["government_debt"]["bank"] == pytest.approx(one.balance["government_debt"]["bank"], rel=1e-9)


class TestTwoRulesForSavings:
    """REQ-21 and REQ-130. By hand: needs 100, tendency 0.5, use of savings 0.025, the surplus is half of income."""

    chosen = {"tendency": 0.5, "use_of_savings": 0.025}

    def test_both_rest_at_the_same_start(self):
        # Income 200, surplus 100: savings rest at 0.5 * 100 / 0.025 = 2000, and all the surplus is spent.
        assert extras_when_savings_follow_surplus(200, 100, 2000, **self.chosen) == pytest.approx(100)
        assert extras_when_people_aim_at_savings(200, 100, 2000, surplus_share=0.5, **self.chosen) == pytest.approx(100)

    def test_they_differ_when_income_rises(self):
        # Income 220. Lags: 50 + 0.5 * 120 = 110. Aims: 120 - 0.025 * (0.5 * 0.5 / 0.025 * 220 - 2000) = 115.
        assert extras_when_savings_follow_surplus(220, 100, 2000, **self.chosen) == pytest.approx(110)
        assert extras_when_people_aim_at_savings(220, 100, 2000, surplus_share=0.5, **self.chosen) == pytest.approx(115)

    def test_short_of_money(self):
        # Income 60, 40 short: lags 50 - 40 = 10. With savings of 400: 10 - 40, so nothing.
        assert extras_when_savings_follow_surplus(60, 100, 2000, **self.chosen) == pytest.approx(10)
        assert extras_when_savings_follow_surplus(60, 100, 400, **self.chosen) == 0
        assert extras_when_people_aim_at_savings(60, 100, 0, surplus_share=0.5, **self.chosen) == 0

    def test_both_give_the_extras_of_the_core_start(self, core):
        income, needs = core.household_income, core.household_needs
        extras = core.household_extras
        assert extras == pytest.approx(13652.05 - 7676.88, abs=0.02)
        args = (income, needs, core.household_savings)
        share = (income - needs) / income
        assert extras_when_savings_follow_surplus(*args, **self.chosen) == pytest.approx(extras, rel=1e-9)
        assert extras_when_people_aim_at_savings(*args, surplus_share=share, **self.chosen) == pytest.approx(
            extras, rel=1e-9
        )


@pytest.mark.parametrize(
    ("world", "settings", "reason"),
    [
        (changed(CORE, ("groups.everybody.children_in_total", 2500)), {}, "more work than"),
        (changed(CORE, ("government.buys", {"X": 900, "Y": 900})), {}, "more work than"),
        (changed(CORE, ("products.X.machines", 400), ("products.Y.machines", 400)), {}, "price"),
        (changed(CORE, ("government.jobs", {"A": 475, "B": 49})), {}, "profession A"),
        (changed(CORE, ("products.X.work", {"B": 0.1}), ("products.Y.work", {"B": 0.3})), {}, "profession A"),
        (changed(CORE, ("government.taxes", {"wages": 0.01, "profits": 0.9, "purchases": 0, "income_from_assets": 0})),
         {}, "tax"),
        (changed(CORE, ("groups.everybody.tendency_to_spend", {"from": 0.94, "to": 0.96})), {}, "debt"),
        (CORE, {"advert_cap": 2, "quit_rate": 0.02, "start_unemployment": 0.032, "match_chance": 0.5}, "advert"),
        (changed(CORE, ("government.taxes.profits", 0.9)), {}, "70%"),
        (changed(CORE, ("government.taxes", dict.fromkeys(CORE["government"]["taxes"], 0))), {}, "bring in nothing"),
        (changed(CORE, ("products.X.first_margin", 0.005)), {"lowest_margin": 0}, "firm that makes X would lose"),
        (changed(CORE, ("bank.jobs", {"A": 8, "B": 8})), {}, "bank would lose"),
        # On the way to this answer the tax rates passed through impossible values, and the reason given was wrong.
        (changed(CORE, ("products.X.first_margin", 0.07), ("products.Y.first_margin", 0.05),
                 ("government.taxes", {"wages": 0.01, "profits": 0.22, "purchases": 0.01, "income_from_assets": 0.13}),
                 ("groups.everybody.tendency_to_spend", {"from": 0.1, "to": 0.6})), {}, "above 70%"),
        (changed(CORE, ("products.X.first_margin", 0.6), ("products.Y.first_margin", 0.6)),
         {"payout": 1, "cash_buffer": 0.5}, "no cash"),
        (changed(CORE, ("groups.everybody.children_in_total", 1950),
                 ("groups.everybody.tendency_to_spend", {"from": 0, "to": 0.2})),
         {"income_support_line": 1.1}, "income support"),
        (changed(CORE, ("products.X.normal", {"adult": 0, "child": 0}),
                 ("products.Y.normal", {"adult": 0, "child": 0})), {}, "normal amount"),
        (changed(THREE, ("products.Z.normal", {"adult": 0, "child": 0}), ("products.X.work", {"A": 0.3, "B": 0.1}),
                 ("government.buys", {"X": 120, "Y": 90})), {}, "profession C: nobody buys"),
        # A price that is only rounding: in a reviewer's economy 0 came out as 1e-15, and was accepted.
        (changed(CORE, ("products.X.work", {"A": 1e-13}), ("products.X.machines", 0), ("products.X.materials", {})),
         {}, "no positive price"),
        # X in packs of 1,000: 1/1,000 of a pack is worth 5.8, and rounding would be seen in the results.
        (changed(CORE, ("products.X.work", {"A": 300, "B": 100}), ("products.X.materials", {"Y": 100}),
                 ("products.X.machines", 20000), ("products.X.normal", {"adult": 0.001, "child": 0.0005}),
                 ("government.buys", {"X": 0.2, "Y": 200})), {}, "product X: only 1.44 units .* smaller units"),
        # A small part of the economy, so the totals do not show it. Its own firm is wrong by a quarter.
        (changed(THREE, ("products.Z.normal", {"adult": 0.00001, "child": 0}), ("government.buys", {"X": 120, "Y": 90}),
                 ("products.Z.work", {"A": 50, "B": 70, "C": 300}),
                 ("products.X.work", {"A": 0.3, "B": 0.1, "C": 0.1})),
         {}, "product Z: only .* smaller units"),
        # The firm without cash is the reason. The search also meets impossible taxes, and the tax was blamed.
        (changed(CORE, ("products.X.first_margin", 0.08), ("products.Y.first_margin", 0.61),
                 ("government.taxes", {"wages": 0.05, "profits": 0.07, "purchases": 0, "income_from_assets": 0.22}),
                 ("groups.everybody.tendency_to_spend", {"from": 0.1, "to": 0.76}),
                 ("groups.everybody.children_in_total", 800), ("government.buys", {"X": 300, "Y": 200})),
         {"payout": 1, "cash_buffer": 0.5}, "firm that makes Y would have no cash"),
        # Starts in which the first month moves something.
        (CORE, {"payout": 0.76},
         "With payout 0.76, cash_buffer 1 and first_margin 12%, .* Y keeps .* in cash and needs .* borrow every month"),
        (CORE, {"cash_buffer": 0.94}, "Raise cash_buffer first"),
        (changed(CORE, ("products.Y.first_margin", 0.045)), {"lowest_margin": 0.05, "cash_buffer": 1.5},
         "Y: first_margin 0.045 is below lowest_margin, 0.05.*Raise first_margin, or lower lowest_margin"),
        (changed(CORE, ("professions.A.beginner_wage", 3), ("professions.B.beginner_wage", 20)), {"cash_buffer": 1.5},
         "A: the pay of a beginner, 3.00, is below wage_floor.*Raise it to at least 5.00"),
    ],
    ids=["children", "government buys", "machines", "jobs outside firms", "not needed", "tax rate", "debt", "adverts",
         "tax just above", "no taxes", "a firm loses", "the bank loses", "low taxes", "no cash", "income support",
         "nothing wanted", "product not bought", "price is rounding", "large packs", "small and dear",
         "cash before tax",
         "payout", "buffer", "lowest margin", "wage floor"],
)  # fmt: skip
def test_a_start_that_cannot_exist_is_refused(world, settings, reason):
    world = changed(world, ("start_unemployment", settings.pop("start_unemployment", 0.05)))
    with pytest.raises(StartRefused, match=reason):
        start_of(world, **settings)


@pytest.mark.parametrize(
    ("world", "settings"),
    [
        (CORE, {"payout": 0.75}),
        (CORE, {"cash_buffer": 0.95}),
        (changed(CORE, ("products.Y.first_margin", 0.05)), {"lowest_margin": 0.05, "cash_buffer": 1.5}),
        (changed(CORE, ("professions.A.beginner_wage", 5), ("professions.B.beginner_wage", 20)), {"cash_buffer": 1.5}),
        # More people earn little, so the average is 10.7 and not 12.25.
        (changed(CORE, ("professions.A.beginner_wage", 4.5), ("professions.B.beginner_wage", 20),
                 ("groups.everybody.people", {"A": 600, "B": 400})), {"cash_buffer": 1.5}),
        # People of the government count too. Among the workers of firms alone the average is higher.
        (changed(CORE, ("professions.A.beginner_wage", 9), ("professions.B.beginner_wage", 20),
                 ("government.jobs", {"A": 250, "B": 49})), {"cash_buffer": 1.5, "wage_floor": 0.6}),
    ],
    ids=["payout", "buffer", "lowest margin", "wage floor", "wage floor by people", "wage floor of all"],
)  # fmt: skip
def test_a_start_just_inside_the_limit_is_accepted(world, settings):
    assert start_of(world, **settings).price["X"] > 0


def test_a_search_that_does_not_settle_says_only_that(monkeypatch):
    monkeypatch.setattr("economy.setup.start.MOST_ROUNDS", 3)
    with pytest.raises(StartRefused, match="did not settle in 3 rounds. This does not prove"):
        start_of(CORE)


def test_too_many_leavers():
    # 30 people look, half of them suit a job: at most 15 can be hired in a month.
    with pytest.raises(StartRefused, match="leave"):
        adverts_needed(leavers=16, looking=30, match_chance=0.5)
    found = adverts_needed(leavers=14, looking=30, match_chance=0.5)
    assert found * (1 - math.exp(-0.5 * 30 / found)) == pytest.approx(14)
