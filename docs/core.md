# The core: one example, worked out

The [spec](spec.md) says which parts are in the core (1.10a), and the [data model](data_model.md) gives the rules. This page does not repeat them. It adds what was missing: **one small economy with all its numbers**, so that the first tests can be
written before any code (REQ-76).

- All numbers are invented. They describe no real economy.
- They were calculated by a throwaway program at the level of **averages**: fractions of people are allowed, and all households of a kind are alike. So this checks the rules and the accounting. It does not check luck, or what happens to single families.
- **Status:** worked out by Claude, not yet reviewed by anybody.

## 1. What is switched on

| | Requirements |
|---|---|
| In the core | REQ-1 to 8, 10 to 14, 20, 21, 23 to 28, 30 to 48, 50 to 54, 56, 58, 60 to 62, 64, 65, 69 to 76, 79 to 86 |
| In the core, in a simple form | REQ-55: the pension fund passes each month's contributions on to the retired. REQ-66: homes exist and wear, rent is fixed, and there is no trade. REQ-68: trade is off |
| Before any conclusion, not for the first run | REQ-77, 78, 87 to 94, 99 |
| Off | REQ-15 to 19, 22, 29, 49, 57, 59, 63, 67, and the central bank's rule in REQ-56 |

## 2. What the user gives

```yaml
professions:
  A: {people: 500, first_going_wage: 10}
  B: {people: 500, first_going_wage: 10}
people:
  households: 500 couples of working age with 400 children, and 100 retired couples
  homes: 600, of them 360 lived in by their owners and 240 rented from households of working age, at 4 a month
  owners_of_all_shares: households of working age
products:                       # work in beginner months per unit, before scaling
  X: {necessity: 0.8, normal_amount_adult: 1.0, work: {A: 0.3, B: 0.1}, materials: {Y: 0.1}, machines: 20, first_margin: 0.12, reaction_to_price: 1}
  Y: {necessity: 0.3, normal_amount_adult: 0.8, work: {A: 0.1, B: 0.3}, materials: {},       machines: 20, first_margin: 0.12, reaction_to_price: 1}
child_normal_amount: half of an adult
machines_are_made_of: Y
home_size: 100 units of Y       # wears by HOME WEAR a month and is repaired by its owner
jobs_outside_firms: {government: {A: 49, B: 49}, bank: {A: 1, B: 1}}
government_buys: {X: 200, Y: 200}
tax_rates_before_scaling: {wages: 0.20, profits: 0.25, purchases: 0.10, income_from_assets: 0.20}
settings: the first values of spec 1.14
```

This is a sketch of the content. The exact form of the file is not decided.

## 3. The start

Calculated by the nine steps of the data model, 5a.

| | | |
|---|---|---|
| People with a job | 950 of 1,000 | 475 in each profession, average level 1.5, average wage 15 |
| Scale of the recipes | A × 1.0255, B × 0.9758 | On average 1: only the mix is corrected |
| Scale of the tax rates | × 0.9421 | Wages 18.84%, profits 23.55%, purchases 9.42%, income from assets 18.84% |
| Made in a month | X 1,514.58, Y 1,672.92 | |
| Cost of one unit | X 5.1125, Y 4.5082 | |
| Price | X 5.7260, Y 5.0492 | Cost × 1.12 |
| Jobs in firm X | A 310.63, B 98.53 | |
| Jobs in firm Y | A 114.37, B 326.47 | |
| Each month, in each profession | 7.125 leave, 7.499 jobs are advertised, 7.125 people are hired | Tightness 0.1892, share filled 0.9502 |
| Use of Y | households 880.83, repairs 90, materials 151.46, machines 350.62, government 200 | Together 1,672.92 |

**Check by hand, the price of X.** Work: 0.3 × 1.0255 × 10 + 0.1 × 0.9758 × 10 = 4.0522. Materials: 0.1 × 5.0492 = 0.5049. Wear: 20 × 1.1 × 0.005 × 5.0492 = 0.5554. Together 5.1125; with the margin 5.7260.

**Who owns and who owes at the start**

| | Households | Firms | Bank | Government | Sum |
|---|---|---|---|---|---|
| Deposits | 86,571.6 | 16,159.3 | −102,730.9 | | 0 |
| Loans | | −35,407.2 | 35,407.2 | | 0 |
| Government debt | | | 71,572.6 | −71,572.6 | 0 |
| The bank's own capital | | | 4,248.9 | | 12% of its loans |
| Machines | | 354,071.8 | | | real |
| Goods in stock, at cost | | 7,642.5 | | | real |

Materials in hand (151.46 units of Y) and homes are real things too, and are not in the table.

## 4. A month with no change

| Flow | Households | Firms | Bank | Pension fund | Government |
|---|---|---|---|---|---|
| Wages | 14,250.0 | −12,750.0 | −30.0 |  | −1,470.0 |
| Tax on wages | −2,685.0 |  |  |  | 2,685.0 |
| Pension contributions | −1,710.0 |  |  | 1,710.0 |  |
| Pensions | 1,710.0 |  |  | −1,710.0 |  |
| Unemployment benefit | 375.0 |  |  |  | −375.0 |
| Child allowance | 633.8 |  |  |  | −633.8 |
| Interest on deposits | 72.1 | 13.5 | −85.6 |  |  |
| Interest on government debt |  |  | 119.3 |  | −119.3 |
| Interest on loans |  | −118.0 | 118.0 |  |  |
| Purchases by households, with repairs | −12,429.2 | 12,429.2 |  |  |  |
| Tax on purchases | −1,171.0 |  |  |  | 1,171.0 |
| Purchases by the government |  | 2,155.0 |  |  | −2,155.0 |
| Rent, from one household to another | −960.0 +960.0 | | | | |
| Tax on profits |  | −407.4 | −28.7 |  | 436.0 |
| Dividends | 1,415.3 | −1,322.3 | −93.0 |  |  |
| Tax on income from assets | −461.2 |  |  |  | 461.2 |
| **Came in − went out** | **0** | **0** | **0** | **0** | **0** |

Every row adds up to zero, and so does every column: nobody becomes richer or poorer. The program ran 240 such months, and no number moved.

Materials and machines are paid by one firm to another, so they are not seen in the column of firms.

## 5. The first month of a change

**The change:** from this month, one unit of X needs **10% less work of profession A**, at once and permanently. Everything starts as in section 3.

| Step | What happens | Result |
|---|---|---|
| 1 | Work of A in one unit of X | 0.3076 → 0.2769 |
| 2 | Cost of X | 5.1125 → 4.8049. The saving is 0.3076, and half of it, 0.1538, is kept |
| 2 | Price of X | (4.8049 + 0.1538) × 1.12 = 5.5537, which is 3.0% lower. The margin becomes 0.1559 |
| 2 | Plans | The same as before, because firms look at last month's demand |
| 3 | Firm X has 310.63 jobs of A and needs 279.57 | 4.66 leave and are not replaced; 15.53 are dismissed, the most allowed; 290.44 stay |
| 3 | Looking for work in A | 25 + 7.12 who left + 15.53 dismissed = 47.66. Only 2.47 are hired, by the other employers |
| 3 | People without a job | A: 25 → 45.19, 9.0% of A. B: 25, no change. All: 7.0% |
| 3 | Tightness in A | 0.1892 → 0.0516. Wages do not move yet: they follow next month |
| 5 | Production | The same as before |
| 6 | Income of households of working age | 12,846.9 → 12,788.9 |
| 8 | Needs of all households | 10,330.9 → 10,119.7, because X is cheaper |
| 8 | Wanted: X | 1,514.6 → 1,523.4; the stock falls from 757.3 to 748.5 |
| 8 | Wanted: Y | 1,672.9 → 1,680.4 |
| 10 | Profit of firm X before tax | 880.0 → 826.0. It **falls** in the first month: the firm still pays people it does not need |
| 11 | Government debt | grows by 195.6 |

| Flow | Households | Firms | Bank | Pension fund | Government |
|---|---|---|---|---|---|
| Wages | 13,947.1 | −12,447.1 | −30.0 |  | −1,470.0 |
| Tax on wages | −2,627.9 |  |  |  | 2,627.9 |
| Pension contributions | −1,673.7 |  |  | 1,673.7 |  |
| Pensions | 1,673.7 |  |  | −1,673.7 |  |
| Unemployment benefit | 526.4 |  |  |  | −526.4 |
| Child allowance | 633.8 |  |  |  | −633.8 |
| Interest on deposits | 72.1 | 13.5 | −85.6 |  |  |
| Interest on government debt |  |  | 119.3 |  | −119.3 |
| Interest on loans |  | −118.0 | 118.0 |  |  |
| Purchases by households, with repairs | −12,289.6 | 12,289.6 |  |  |  |
| Tax on purchases | −1,157.8 |  |  |  | 1,157.8 |
| Purchases by the government |  | 2,120.6 |  |  | −2,120.6 |
| Rent, from one household to another | −960.0 +960.0 | | | | |
| Tax on profits |  | −395.6 | −28.7 |  | 424.3 |
| Dividends | 1,433.0 | −1,339.9 | −93.0 |  |  |
| Tax on income from assets | −464.5 |  |  |  | 464.5 |
| **Came in − went out** | **72.7** | **122.9** | **0** | **0** | **−195.6** |

Every row still adds up to zero. The last line says who has more money in the bank after this month: households and firms together, by exactly what the government borrowed.

**How to read it.** These are the numbers of one month. They say nothing about where the change ends.

## 6. The tests that come from this page

1. From the file of section 2 the program calculates the start of section 3.
2. With no change, one month gives the table of section 4, and 240 months leave every number where it was.
3. With the change, one month gives the numbers of section 5.
4. In all of them every row, and every wallet, adds up exactly.

Tests 1 to 3 compare averages, up to the rounding of 2a. A version with whole people comes near them but cannot be equal, and needs its own example. **That one is still missing.**

## 7. What working it out corrected

| Found | Corrected in |
|---|---|
| The size of the recipes cannot be calculated: all recipes 20% smaller also gives a start, with the same people at work. Only the mix of professions can | Data model, 5a, step 5 |
| The rule for paying out did not say when the cash is counted. Counted at the start of the month, firms paid out 132.3 a month more than they earned, and nothing was at rest | REQ-44 |
| Nothing said who pays for the repair of homes, and when | REQ-27 |
| Nothing said whether people who are dismissed apply in the same month | REQ-32 |
| Savings and the wallet are not the same: the wallet also holds last month's income from assets | Data model, 5a, step 6 |
