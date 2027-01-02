# The core: one example, worked out twice

The [spec](spec.md) says which parts are in the core (1.10a), and the [data model](data_model.md) gives the rules. This page adds **one small economy with all its numbers**, so that the first tests can be written before any code (REQ-76).

- All numbers are invented. They describe no real economy, and **nothing here is a forecast**.
- Sections 3 to 5 are calculated with **averages**: fractions of people are allowed, and all households are alike. Section 6 is calculated with **1,000 single people** in 500 households, and with luck. Both by throwaway programs that are not in the repo.
- **Status: approved by the owner on 2027-01-02,** as the definition of the core. **After the approval two of its rules were corrected** (REQ-44 and REQ-47, see section 8), and section 6 was calculated again; the earthquakes came out clearly milder. Sections 3 to 5 did not change. The owner has not confirmed this yet. An earlier version of sections 3 to 5, with retired people and homes, was recalculated by an independent reviewer from the written rules alone, and all 12 compared numbers were the same. The simpler version was checked by three reviewers; one of them rebuilt it from the written rules (section 6). The table for half of the machines, and the numbers of this last run, are newer than that check.

## 1. What is switched on

| | Requirements |
|---|---|
| In the core | REQ-1 to 8, 10 to 14, 20, 21, 23 to 27, 30, 31, 33, 35 to 44, 46 to 48, 50 to 54, 58, 60 to 62, 64, 65, 69 to 76, 79 to 86, 95 to 98, 110, 112, 113 |
| In the core, in a simple form | REQ-32: nobody stops looking. REQ-56: a fixed base rate. REQ-34: no cost in money. REQ-45: what a firm cannot pay is not bought |
| Before any conclusion, not for the first run | REQ-77, 78, 87 to 94, 99, 111 |
| Off | REQ-15 to 19, 22, 28, 29, 49, 55, 57, 59, 63, 66 to 68, and the central bank's rule in REQ-56 |
| Added after the core | REQ-114 to 117: [new products, and policies](extensions.md). REQ-118 to 128: [input model](input_model.md); its form is used in the core, with what it adds switched off |
| Later, not part of the engine | REQ-100 to 109, the screen |

## 2. What the user gives

```yaml
professions:
  A: {people: 500, first_going_wage: 10, skills: {skill_1: 0.8, skill_2: 0.3}}
  B: {people: 500, first_going_wage: 10, skills: {skill_1: 0.3, skill_2: 0.8}}   # missing skill 0.5 in each direction
people:
  households: 500 couples, 400 children (the 250 outside the poor families spread at random), no retired people
  ages: spread evenly from 22 to 62 in each profession
  sorting: 0.5                  # share of couples matched by profession, the others at random
  learning_ability: {average: 0.5, spread: 0.15}
  education: 12 years for everybody
  tendency_to_spend: evenly from 0.3 to 0.7
  owners: a fifth of the households own 60% of all shares, the others the rest
  close_to_the_edge: 50 of the 500 households: those with the lowest sum of the two levels; 3 children, no savings, no shares, tendency 0.95
products:                       # work in beginner months per unit, before scaling
  X: {necessity: 0.8, normal_amount_adult: 1.0, work: {A: 0.3, B: 0.1}, materials: {Y: 0.1}, machines: 20, first_margin: 0.12, reaction_to_price: 1}
  Y: {necessity: 0.3, normal_amount_adult: 0.8, work: {A: 0.1, B: 0.3}, materials: {},       machines: 20, first_margin: 0.12, reaction_to_price: 1}
child_normal_amount: half of an adult
machines_are_made_of: Y
jobs_outside_firms: {government: {A: 49, B: 49}, bank: {A: 1, B: 1}}
government_buys: {X: 200, Y: 200}
government_share_of_needs: 0
tax_rates_before_scaling: {wages: 0.20, profits: 0.25, purchases: 0.10, income_from_assets: 0.20}
settings: the first values of spec 1.14
```

This is a sketch of the content, older than the [input model](input_model.md), which gives the exact form (draft). In sections 3 to 5 everybody out of work receives the benefit, also after 12 months.

## 3. The start

Calculated by the steps of the data model, 5a.

| | | |
|---|---|---|
| People with a job | 950 of 1,000 | 475 in each profession, average level 1.5, average wage 15 |
| Scale of the recipes | A × 1.0524, B × 0.9526 | On average 1: only the mix is corrected |
| Scale of the tax rates | × 0.9905 | Wages 19.81%, profits 24.76%, purchases 9.90%, income from assets 19.81% |
| Made in a month | X 1,435.10, Y 1,752.40 | |
| Cost of one unit | X 5.1586, Y 4.4596 | |
| Price | X 5.7777, Y 4.9947 | Cost × 1.12 |
| Jobs in firm X | A 302.05, B 91.14 | |
| Jobs in firm Y | A 122.95, B 333.86 | |
| Each month, in each profession | 7.125 leave, 7.499 jobs are advertised, 7.125 people are hired | Tightness 0.1892, share filled 0.9502 |
| Use of Y | households 1,058.27, materials 143.51, machines 350.63, government 200 | Together 1,752.40 |

**Check by hand, the price of X.** Work: 0.3 × 1.0524 × 10 + 0.1 × 0.9526 × 10 = 4.1097. Materials: 0.1 × 4.9947 = 0.4995. Wear: 20 × 1.1 × 0.005 × 4.9947 = 0.5494. Together 5.1586; with the margin 5.7777.

**Who owns and who owes at the start**

| | Households | Firms | Bank | Government | Sum |
|---|---|---|---|---|---|
| Deposits | 120,713.7 | 16,059.2 | −136,772.8 | | 0 |
| Loans | | −35,025.4 | 35,025.4 | | 0 |
| Government debt | | | 105,950.5 | −105,950.5 | 0 |
| The bank's own capital | | | 4,203.0 | | 12% of its loans |
| Machines | | 350,253.6 | | | real |
| Goods in stock, at cost | | 7,609.0 | | | real |
| Materials in hand | | 788.5 | | | real |

## 4. A month with no change

| Flow | Households | Firms | Bank | Government |
|---|---|---|---|---|
| Wages | 14,250.0 | −12,750.0 | −30.0 | −1,470.0 |
| Tax on wages | −2,822.9 |  |  | 2,822.9 |
| Unemployment benefit | 375.0 |  |  | −375.0 |
| Child allowance | 639.7 |  |  | −639.7 |
| Interest on deposits | 100.6 | 13.4 | −114.0 |  |
| Interest on government debt |  |  | 176.6 | −176.6 |
| Interest on loans |  | −116.8 | 116.8 |  |
| Purchases by households | −12,421.7 | 12,421.7 |  |  |
| Tax on purchases | −1,230.4 |  |  | 1,230.4 |
| Purchases by the government |  | 2,154.5 |  | −2,154.5 |
| Tax on profits |  | −426.6 | −37.0 | 463.6 |
| Dividends | 1,408.6 | −1,296.2 | −112.4 |  |
| Tax on income from assets | −299.0 |  |  | 299.0 |
| **Came in − went out** | **0** | **0** | **0** | **0** |

Every row adds up to zero, and so does every column. The program ran 240 such months, and no number moved. Materials and machines are paid by one firm to another, so they are not seen here.

## 5. The first month of a change

**The change:** from this month, one unit of X needs **10% less work of profession A**, at once and permanently.

| Step | What happens | Result |
|---|---|---|
| 1 | Work of A in one unit of X | 0.3157 → 0.2841 |
| 2 | Cost of X | 5.1586 → 4.8429. The saving is 0.3157, and half of it, 0.1579, is kept |
| 2 | Price of X | (4.8429 + 0.1579) × 1.12 = 5.6009, which is 3.1% lower. The margin becomes 0.1565 |
| 2 | Plans | The same as before, because firms look at last month's demand |
| 3 | Firm X has 302.05 jobs of A and needs 271.85 | 4.53 leave and are not replaced; 15.10 are dismissed, the most allowed; 282.42 stay |
| 3 | Looking for work in A | 25 + 7.13 who left + 15.10 dismissed = 47.23. Only 2.59 are hired, by the other employers |
| 3 | People without a job | A: 25 → 44.63, 8.9% of A. B: 25, no change. All: 7.0% |
| 3 | Tightness in A | 0.1892 → 0.0547. Wages do not move yet: they follow next month |
| 6 | Income of all households | 13,652.1 → 13,563.1 |
| 8 | Needs of all households | 7,676.9 → 7,490.3, because X is cheaper |
| 8 | Wanted: X | 1,435.1 → 1,446.1; the stock falls from 717.5 to 706.5 |
| 8 | Wanted: Y | 1,752.4 → 1,758.7 |
| 10 | Profit of firm X before tax | 842.4 → 791.4. It **falls** in the first month: the firm still pays people it does not need |
| 11 | Government debt | grows by 190.7 |

| Flow | Households | Firms | Bank | Government |
|---|---|---|---|---|
| Wages | 13,955.5 | −12,455.5 | −30.0 | −1,470.0 |
| Tax on wages | −2,764.6 |  |  | 2,764.6 |
| Unemployment benefit | 522.3 |  |  | −522.3 |
| Child allowance | 639.7 |  |  | −639.7 |
| Interest on deposits | 100.6 | 13.4 | −114.0 |  |
| Interest on government debt |  |  | 176.6 | −176.6 |
| Interest on loans |  | −116.8 | 116.8 |  |
| Purchases by households | −12,296.4 | 12,296.4 |  |  |
| Tax on purchases | −1,217.9 |  |  | 1,217.9 |
| Purchases by the government |  | 2,119.1 |  | −2,119.1 |
| Tax on profits |  | −414.8 | −37.0 | 451.8 |
| Dividends | 1,427.5 | −1,315.1 | −112.4 |  |
| Tax on income from assets | −302.7 |  |  | 302.7 |
| **Came in − went out** | **64.0** | **126.7** | **0** | **−190.7** |

Every row still adds up to zero. Households and firms together have more money in the bank, by exactly what the government borrowed.

## 6. The same economy with 1,000 single people

Each person has an age, experience, ability and partner of their own, and everything that depends on a chance is drawn. 50 of the 500 households start close to the edge. Money balanced in every month of every run.

**An independent reviewer wrote a second program from the written rules alone,** before seeing this section, and ran it with 10 seeds. His averages were the same as in sections 3 to 5, and for the changes he ran (40% less work, 40% more work, a quarter of the machines) the order of who is hurt was the same.

**With no change,** 20 runs of 240 months: unemployment 5.6% on average (single runs 5.4% to 5.9%), prices 3% above the calculated start, production 1% below it. About 14% of the poor families are in hardship in an average month. So whole people settle **near** the calculated start, not on it.

**With a change,** always compared with the same run without it. Averages of 30 runs; the change begins after 120 quiet months; "over 5 years" is equal monthly steps. *Can buy* is income compared with the price of needs, for the same households in both runs, grouped by the professions of the two adults at the beginning. Year 1, 3 and 10 are the averages of months 1-12, 25-36 and 109-120 after the change began.

| Change | Largest change in unemployment (6 months), points | Adults with a job, year 3 / year 10, points | Largest change in production (3 months) | Can buy, year 3: A+A / A+B / B+B | Can buy, year 10: A+A / A+B / B+B |
|---|---|---|---|---|---|
| All spend 10% less for 3 months | +2.3 | 0 / 0 | −4% | 0 / 0 / 0% | 0 / 0 / 0% |
| X needs 20% less work of A, over 5 years | +2.8 | −2 / −3 | +4% | −2 / +3 / +7% | +4 / +6 / +8% |
| X needs 40% less work of A, over 5 years | +5.9 | −4 / −5 | +8% | −2 / +6 / +13% | +12 / +13 / +14% |
| The same 40%, at once | +6.8 | −9 / −5 | +10% | −1 / +11 / +23% | +13 / +15 / +15% |
| Y needs 40% less work of B, over 5 years | +5.9 | −4 / −7 | +10% | +8 / +2 / −4% | +6 / +6 / +6% |
| X needs 40% **more** work of A, over 5 years | −4.1 | +3 / +3 | −16% | −3 / −8 / −14% | −7 / −20 / −32% |
| A quarter of the machines of X is destroyed | +4.8 | −5 / +1 | −7% | −10 / −8 / −7% | +1 / 0 / −2% |
| Half of the machines of X is destroyed | +7.3 | −2 / +1 | −20% | −13 / −6 / +2% | +1 / −1 / −4% |
| Half of the extras spent on X move to Y | −0.6 | −1 / 0 | −2% | −6 / +1 / +9% | +1 / 0 / −1% |

People in training are about 2% of the adults in the large changes, and count neither as unemployed nor as having a job.

### Who goes short

In hardship = misses more than 5% of its needs, for lack of money or of goods (the 5% is Claude's proposal). What the change **adds**, in points:

| Change | All households: year 1 / 3 / 10 | The poor families: year 1 / 3 / 10 | All households, average of 10 years |
|---|---|---|---|
| X needs 40% less work of A, over 5 years | 0 / 0 / −1 | +1 / +2 / −6 | −0.2 |
| X needs 40% **more** work of A, over 5 years | 0 / +4 / +9 | +2 / +39 / +76 | +6.2 |
| A quarter of the machines of X is destroyed | +1 / +2 / +1 | +9 / +20 / +5 | +1.1 |
| Half of the machines of X is destroyed | **+51** / +2 / +2 | +47 / +19 / +21 | +7.4 |
| Half of the extras spent on X move to Y | 0 / +1 / 0 | 0 / +9 / +2 | +0.3 |

- **When half of the machines is gone, there are not enough goods for the needs of everybody.** In the first months most households go short, also those with money (84% in the run we looked at).
- Otherwise the poor are hurt most **by what makes needs expensive.** Most of X is a need, and its price rises when it is scarce.
- When half of the machines is gone, hardship is back to normal after about 12 years, and the machines after about 20 (10 runs of 30 years). It is not a straight way back: the poor families have a second bad time around year 8 (+41 points). We have not explained it yet.
- When half is destroyed, families of B+B lose less in year 3 than when a quarter is. That is not an error: machines are made by Y, which employs mostly B, and more has to be rebuilt. Over ten years hardship is about seven times as high.

**What held in every version we tried** (`<HOLD>` 0.5; no retraining; `<COMPETITION>` 0 and 1; a harder move; more concentrated ownership; 10 runs each): when X needs less work of A, couples of A+A do worst, A+B are in between, and B+B do best, in year 3. In the table above this was so in all 30 runs. These versions were run again after the corrections, with the same result.

**What did not hold, or is undetermined**

- **Whether saved work raises or lowers hardship for all.** With `<COMPETITION>` 0 it is a little higher over ten years (+0.5), with 0.5 a little lower (−0.2), with 1 lower (−0.7). Undetermined.
- **How badly A+A end.** With retraining they can buy 12% more in year 10; without it 16% less. So retraining decides the result, and the table of moves must always be examined.
- **The order in year 10** is clear without retraining, and nearly gone with it.
- **After a quarter of the machines is destroyed,** A+A were hurt most in 26 of 30 runs, by a small difference. Before the correction of the price rule it looked like luck. Not examined with other settings, so undetermined.
- **Unemployment after a technology change** is higher after 10 years in every version. That is built in (REQ-112), and is not a conclusion.

### A first policy: investing in reskilling

Reviewed, and run again with the corrected rules. X needs 40% less work of A over 5 years, and moving is hard: three quarters of a skill are missing. 30 runs each. *Reskilling* = from the beginning of the change, training takes half the time, nobody fails, and it is offered after 3 months without work instead of 6. It costs 6 a month for each person in training, paid by the government. The government buys product Y with it. All three effects and the cost are guesses. *Same money* = what reskilling cost in each month, paid to people out of work in equal parts.

| Compared with no change, points or % | Do nothing | Reskilling | Same money | Higher benefit (70% of the wage instead of 50%) |
|---|---|---|---|---|
| Adults with a job, year 3 | −4.4 | −3.2 | −3.8 | −3.8 |
| Adults with a job, year 10 | −6.3 | −5.3 | −6.4 | −5.7 |
| Can buy, year 10: A+A / A+B / B+B | +6 / +12 / +17% | **+11** / +13 / **+15%** | +6 / +11 / +17% | +7 / +13 / +18% |
| Poor families in hardship, average of 10 years | 0 | −2 | −2 | **−10** |
| Spent on training, or given as money, 10 years | 0 | 12,600 | 12,600 | 0 |
| Tax on wages, year 10 | +0.6 | +0.4 | +1.0 | +1.5 |
| Spent on benefits and support, more than without the change | 30,400 | 22,900 | 31,000 | 60,700 |

- **Reskilling shares the jobs more equally, but creates few.** Those who were hit gain, and the others gain less, because more people look for work in B. In the core the number of jobs hardly grows, whatever people learn. New products can change that, if people spend more: [New products, and policies](extensions.md).
- Reskilling pays back about 60% of its cost through lower benefits, in this example.
- The higher benefit helps the poorest much more, and costs much more.

**Why the bank does not lend to households in the core.** We tried it: poor families lived on loans for years, and after a quarter of the machines was destroyed their hardship appeared mostly in year 10, when incomes were almost normal again.

**Not tried:** the version "without luck" of REQ-13.

## 7. The tests that come from this page

1. The program calculates the start of section 3 from the file of section 2.
2. It can also run with **averages** (households with a weight that may be a fraction). Then one month gives the tables of sections 4 and 5, to the last printed digit, and 240 quiet months move nothing.
3. With single people and no change, 20 runs of 240 months, the average over all runs and months: unemployment between 4.5% and 6.5%, price level within 7% and production within 5% of section 3. The limits are provisional.
4. With single people, the setup of section 6 and 30 runs: for each change, the same order of A+A, A+B and B+B in year 3 wherever the groups of section 6 differ by 3 points or more, and the same sign of hardship of the poor families wherever it is 5 points or more.
5. In all of them every row, and every wallet, adds up exactly.

## 8. What working it out corrected

| Found | Corrected in |
|---|---|
| The size of the recipes cannot be calculated, only the mix of professions | Data model, 5a, step 5 |
| The rule for paying out did not say when the cash is counted | REQ-44 |
| Nothing said whether people who are dismissed apply in the same month | REQ-32 |
| The wallet also holds last month's income from assets | Data model, 5a, step 6 |
| After an earthquake, firms earned more for ten years, because the price of the shortage never went away | REQ-47, `<FADE>` |
| **After the approval:** that price still had no limit, and did not fade while goods were missing. A quarter of the machines gave five times the hardship it gives now | REQ-47 |
| **After the approval:** a firm that misses any machine paid its owners nothing, and collected money | REQ-44 |
| From work to whole people | REQ-31 |
| A firm without spare materials is stopped by every small rise in sales | Data model, section 6 |
