# The core: one example, worked out twice

The [spec](spec.md) says which parts are in the core (1.10a), and the [data model](data_model.md) gives the rules. This page adds **one small economy with all its numbers**, so that the first tests can be written before any code (REQ-76).

- All numbers are invented. They describe no real economy, and **nothing here is a forecast**.
- Sections 3 to 5 are calculated with **averages**: fractions of people are allowed, and all households are alike. Section 6 is calculated with **1,000 single people** in 500 households, and with luck. Both by throwaway programs that are not in the repo.
- **Status: approved by the owner on 2027-01-02,** as the definition of the core. **After the approval three of its rules were corrected** (REQ-35, 44 and 47, see section 8) and a second set of choices was added (REQ-130). The owner adopted this with the big review. Section 6 was calculated again with them; its new numbers were not reviewed. Sections 3 to 5 did not change. An earlier version of sections 3 to 5, with retired people and homes, was recalculated by an independent reviewer from the written rules alone, and all 12 compared numbers were the same. The simpler version was checked by three reviewers; one of them rebuilt it from the written rules (section 6). The table for half of the machines, and the numbers of this last run, are newer than that check.

## 1. What is switched on

| | Requirements |
|---|---|
| In the core | REQ-1 to 8, 10 to 14, 20, 21, 23 to 27, 30, 31, 33, 35 to 44, 46 to 48, 50 to 54, 58, 60 to 62, 64, 65, 69 to 76, 79 to 86, 95 to 98, 110, 112, 113 |
| In the core, in a simple form | REQ-32: nobody stops looking. REQ-56: a fixed base rate. REQ-34: no cost in money. REQ-45: what a firm cannot pay is not bought |
| Before any conclusion, not for the first run | REQ-77, 78, 87 to 94, 99, 111 |
| Off | REQ-15 to 19, 22, 28, 29, 49, 55, 57, 59, 63, 66 to 68, and the central bank's rule in REQ-56 |
| How every result is measured and shown | REQ-130 to 134 |
| The first step after the core | REQ-129: people are replaced |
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

This is a sketch of the content, older than the [input model](input_model.md), which gives the exact form (draft). In sections 3 to 5 everybody out of work receives the benefit, also after 12 months; in section 6 for 12 months.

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

**Two sets of choices, always both** (REQ-130). *Lags* = savings follow the surplus, the government buys fixed units, half of a saving reaches the price. *Keeps up* = people aim at a fixed number of months of income, the government buys for fixed money, the whole saving reaches the price. Sections 3 to 5 use *lags*; both have the same start.

**With no change,** 20 runs of 240 months:

| | Unemployment, average (single runs) | Prices against the calculated start | Production | Poor families in hardship, average month |
|---|---|---|---|---|
| Lags | 5.5% (5.3 to 5.8) | +3% | −1% | 13% |
| Keeps up | 5.1% (4.8 to 5.4) | +5% | 0% | 7% |

So whole people settle **near** the calculated start, not on it.

**With a change,** always compared with the same run without it. Averages of 30 runs; the change begins after 120 quiet months; "over 5 years" is equal monthly steps. *Can buy* is income compared with the price of needs, for the same households in both runs, grouped by the professions of the two adults at the beginning. Year 1, 3 and 10 are the averages of months 1-12, 25-36 and 109-120. **In each cell: lags ; keeps up.** Points are percentage points.

| Change | Largest change in unemployment (6 months), points | Adults with a job, year 3, points | Year 10 | Largest change in production (3 months) |
|---|---|---|---|---|
| All spend 10% less for 3 months | +2.3 ; +2.6 | 0 ; 0 | 0 ; 0 | −4% ; −4% |
| X needs 20% less work of A, over 5 years | +2.7 ; −0.7 | −2 ; 0 | −3 ; 0 | +4% ; +8% |
| X needs 40% less work of A, over 5 years | +5.3 ; −1.3 | −4 ; −1 | −5 ; +1 | +10% ; +17% |
| The same 40%, at once | +6.6 ; +4.9 | −9 ; −4 | −4 ; +2 | +11% ; +18% |
| Y needs 40% less work of B, over 5 years | +5.7 ; +4.1 | −4 ; −2 | −6 ; −3 | +11% ; +16% |
| X needs 40% **more** work of A, over 5 years | −3.9 ; +1.4 | +3 ; −2 | +3 ; −1 | −16% ; −17% |
| A quarter of the machines of X is destroyed | +4.7 ; +6.6 | −4 ; −5 | +1 ; +1 | −7% ; −8% |
| Half of the machines of X is destroyed | +7.3 ; +7.3 | −2 ; −4 | +1 ; +1 | −20% ; −20% |
| Half of the extras spent on X move to Y | −0.7 ; −0.8 | −1 ; −1 | 0 ; 0 | −1% ; −2% |

| Change | Can buy, year 3, A+A / A+B / B+B: lags | keeps up | Year 10: lags | keeps up |
|---|---|---|---|---|
| X needs 20% less work of A | −1 / +3 / +7% | +1 / +5 / +10% | +5 / +6 / +8% | +10 / +11 / +12% |
| X needs 40% less work of A | −2 / +6 / +14% | +2 / +11 / +20% | +14 / +14 / +15% | +25 / +25 / +24% |
| The same 40%, at once | −2 / +12 / +24% | +3 / +17 / +30% | +15 / +16 / +16% | +32 / +26 / +21% |
| Y needs 40% less work of B | +9 / +2 / −5% | +10 / +2 / −5% | +7 / +7 / +8% | +4 / +7 / +9% |
| X needs 40% **more** work of A | −3 / −8 / −13% | −4 / −11 / −18% | −6 / −20 / −34% | −18 / −17 / −16% |
| A quarter of the machines of X is destroyed | −10 / −8 / −6% | −10 / −9 / −8% | +1 / 0 / −1% | 0 / 0 / −1% |
| Half of the machines of X is destroyed | −12 / −5 / +2% | −13 / −7 / −1% | +3 / −1 / −5% | +1 / −1 / −4% |
| Half of the extras spent on X move to Y | −6 / +2 / +9% | −6 / +1 / +9% | +1 / 0 / 0% | +1 / 0 / −1% |

People in training are about 2% of the adults in the large changes, and count neither as unemployed nor as having a job.

### Who goes short

In hardship = misses more than 5% of its needs, for lack of money or of goods. What the change **adds**, in points:

| Change | The poor families, year 1 / 3 / 10: lags | keeps up | All households, average of 10 years: lags ; keeps up |
|---|---|---|---|
| X needs 40% less work of A, over 5 years | +1 / +2 / −9 | −1 / 0 / −6 | −0.3 ; −0.2 |
| X needs 40% **more** work of A, over 5 years | +1 / +39 / +72 | +6 / +51 / +93 | +6.1 ; +6.9 |
| A quarter of the machines of X is destroyed | +9 / +19 / +2 | +9 / +21 / +3 | +1.0 ; +1.2 |
| Half of the machines of X is destroyed | +46 / +18 / +19 | +51 / +20 / +12 | +7.1 ; +7.2 |
| Half of the extras spent on X move to Y | 0 / +8 / +1 | +1 / +11 / +1 | +0.2 ; +0.4 |

- **When half of the machines is gone, there are not enough goods for the needs of everybody.** In the first year about half of all households go short, also those with money.
- Otherwise the poor are hurt most **by what makes needs expensive.** Most of X is a need, and its price rises when it is scarce.
- Rebuilding is not a straight way back. With the earlier rule for pay, hardship was normal again after about 12 years and the machines after about 20, and the poor families had a second bad time around year 8 (+41 points). We have not explained it.
- When half is destroyed, families of B+B lose less in year 3 than when a quarter is. That is not an error: machines are made by Y, which employs mostly B, and more has to be rebuilt. Over ten years hardship is about seven times as high.

### What holds, and what does not

**Holds in both sets, in all 30 runs each, in year 3:** when X needs less work of A, families of A+A do worst, A+B are in between, and B+B do best. When Y needs less work of B it is the other way round. (With the earlier rule for pay it also held with `<HOLD>` 0.5, without retraining, with a harder move and with more concentrated ownership.)

**Undetermined:**

- **How many jobs remain.** After 40% less work: 5 points fewer in year 10 when spending lags, 1 point more when it keeps up. This is the most important lesson of this page: the answer came from our choices, not from the technology.
- **The history test** (REQ-131). Everything needs less work every year for 20 years. Unemployment, points:

| | 1% a year, year 10 / 20 | 2% a year, year 10 / 20 |
|---|---|---|
| Lags | +3 / +7 | +7 / +15 |
| Keeps up | −1 / −1 | +4 / +5 |

So *lags* could not show a long time of growing efficiency without growing unemployment, and *keeps up* only when it is slow. We do not know why yet.

- **How badly A+A end.** It depends on who can move, see below.

### When people are replaced

The same, but who reaches the end of working life is replaced in the same household by a young adult, who chooses a profession (REQ-129). X needs 40% less work of A over 5 years; 6 to 10 runs.

| Can buy, year 10: A+A / A+B / B+B | Nobody is replaced | People are replaced |
|---|---|---|
| Lags, with retraining | +14 / +14 / +15% | +15 / +15 / +14% |
| Lags, **without** retraining | −16 / +10 / +36% | **+6** / +15 / +24% |
| Keeps up, **without** retraining | −20 / +20 / +60% | **+13** / +28 / +43% |

- **Young people who choose the other profession do much of what retraining did.** So a result without them makes retraining look more important than it is. The order in year 3 stays.
- **A gap:** families close to the edge slowly stop being so, because their adults are replaced, and hardship almost disappears (from 13% of them to below 1%). Until that is solved nothing is said about hardship with people replaced (Q27).

### A first policy: investing in reskilling

X needs 40% less work of A over 5 years, and moving is hard: three quarters of a skill are missing. 12 runs each. *Reskilling* = from the beginning of the change, training takes half the time, nobody fails, and it is offered after 3 months without work instead of 6. *Half as good* = three quarters of the time, half of the failures. It costs 6 a month for each person in training, paid by the government, which buys product Y with it. *Same money* = what reskilling cost in each month, paid to people out of work in equal parts. All effects and the cost are guesses.

| Compared with no change | Jobs, year 3 / 10 / 20, points | Poor families in hardship, average of 10 years, points | Can buy, year 10: A+A / A+B / B+B | Debt of the government, year 10 |
|---|---|---|---|---|
| **Lags:** nothing | −4.2 / −5.5 / −2.9 | 0 | +7 / +14 / +20% | +1,800 |
| reskilling | −3.0 / −4.3 / −2.8 | −2 | +13 / +14 / +16% | +300 |
| half as good | −3.1 / −4.5 / −2.8 | 0 | +12 / +14 / +15% | +3,100 |
| same money | −3.6 / −5.6 / −2.7 | −2 | +7 / +13 / +19% | +3,800 |
| **Keeps up:** nothing | −1.2 / +0.2 / +2.1 | 0 | +15 / +25 / +36% | −6,000 |
| reskilling | −0.5 / +0.3 / +2.1 | −3 | +27 / +23 / +21% | −6,300 |
| same money | −0.8 / +0.3 / +2.3 | 0 | +15 / +26 / +37% | −4,700 |
| **Lags, people replaced:** nothing | −4.5 / −4.6 / −2.8 | not used (Q27) | +14 / +14 / +14% | −1,100 |
| reskilling | −3.5 / −4.2 / −3.0 | | +15 / +14 / +15% | −900 |
| same money | −4.0 / −4.5 / −2.8 | | +15 / +14 / +14% | +600 |
| **Keeps up, people replaced:** nothing | −1.0 / +0.2 / +1.8 | | +23 / +22 / +21% | −6,000 |
| reskilling | −0.4 / +0.6 / +1.4 | | +26 / +23 / +20% | −7,600 |
| same money | −0.6 / +0.2 / +2.0 | | +22 / +21 / +21% | −4,300 |

- **Reskilling helps early in every case:** about 1 point more people with a job in year 3.
- **It shares the gain more equally,** when nobody is replaced. When people are replaced, most of this advantage is gone.
- **After 20 years it makes no difference** to the number of jobs that is larger than about half a point.
- An earlier version of this page said that reskilling pays back about 60% of its cost; that was one set of choices and is not repeated.

**Why the bank does not lend to households in the core.** We tried it: poor families lived on loans for years, and after a quarter of the machines was destroyed their hardship appeared mostly in year 10, when incomes were almost normal again.

## 7. The tests that come from this page

1. The program calculates the start of section 3 from the file of section 2.
2. It can also run with **averages** (households with a weight that may be a fraction). Then one month gives the tables of sections 4 and 5, to the last printed digit, and 240 quiet months move nothing.
3. *(Comparison with an earlier prototype, not a proof: if it differs, both are examined.)* With single people and no change, 20 runs of 240 months, the average over all runs and months: unemployment between 4.5% and 6.5%, price level within 7% and production within 5% of section 3. The limits are provisional.
4. *(The same.)* With single people, the setup of section 6 and 30 runs: for each change, the same order of A+A, A+B and B+B in year 3 wherever the groups of section 6 differ by 3 points or more, and the same sign of hardship of the poor families wherever it is 5 points or more.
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
| **After the approval:** pay could fall by at most about 24%, and rise without such a limit | REQ-35 |
| **After the approval:** three quiet choices decided how many jobs remain | REQ-112, 130 |
