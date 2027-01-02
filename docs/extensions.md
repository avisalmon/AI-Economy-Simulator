# New products, and policies: first test

This page belongs to the two parts that come after the [core](core.md): **policies** (REQ-115 to 117) and **new products with updated skills** (REQ-114). The requirements are in the [spec](spec.md).

- **Status: adopted by the owner on 2027-01-02, with the corrections of the big review.** The numbers were calculated again with the corrected rules, and were not reviewed.
- Same invented economy as in the core example, 1,000 people, in a throwaway program that is not in the repo. 8 runs for each row.
- **Nothing here is a forecast.** Look at directions and comparisons, not at sizes. "Points" are percentage points: from 94% to 92% of the adults is −2 points.

## 1. The rules for a new product

### Where the money comes from

The user sets two numbers: which **share** of the extras goes to the new product (extras = what people spend beyond needs), and **`<NEW MONEY>`**, from 0 to 1.

| Each month | Rule |
|---|---|
| People want to spend on it | `share × extras`. The share grows in equal steps over 36 months. Its price decides how many units that is |
| People really spend on it | At most what was made |
| Total extras become | `extras + NEW MONEY × what was really spent on it`, never more than the wallet holds |
| The other products get | The rest. So they lose `(1 − NEW MONEY)` of what was really spent on the new one |

With 0, every coin spent on it is missing at the other products. With 1 it all comes on top, from money that people would have saved. **Then people save less for as long as it lasts;** each result shows their savings against the run without it, and a run in which they fall below half is marked. Nobody needs the product to live (necessity 0).

### What it takes to make it

These are guesses for the test. Per unit: 0.1 month of work of B and 0.3 of C, not scaled like the other recipes; no materials; 20 of machines; first margin 0.12. It appears 24 months after the change begins.

| Profession | Skill 1 | Skill 2 | Skill 3 | Missing for A | Missing for B |
|---|---|---|---|---|---|
| A | 0.8 | 0.3 | 0 | | 0.5 |
| B | 0.3 | 0.8 | 0 | 0.5 | |
| C, **near**: an updated A | 0.7 | 0.3 | 0.3 | 0.3 | 0.7 |
| C, **far** | 0.3 | 0.3 | 0.8 | 0.8 | 0.8 |

Nobody has all the skills of C at the start, in both cases. Near only means that learning is shorter.

### How it starts

"Young" = the first 60 months.

1. **Demand.** The firm expects what people **want** to buy, also while the shops are empty.
2. **Machines.** While it is young it buys each month the wear and 1/12 of the missing machines (wanted, spare ones included, less present). This replaces REQ-43. Later REQ-43 holds.
3. **Who pays.** While it is young, half of the price of these machines, and wages, materials, imports and interest that its own cash does not cover, are paid by households that have more than `<SPARE MONEY>` (12) months of needs, last month's income from assets not counted: in proportion to what they have above that, and together at most half of it. They get shares in proportion to what they paid. The rest is a loan, limited only by the bank's capital. What nobody pays is not bought. In the month this belongs to step 4; in the test they paid after their shopping.
4. **Hiring.** C, the profession with the most missing skill, is hired for the whole plan. B is hired, and machines are bought, only for what the people of C can make: for B up to 1.1 times that, for machines up to 1.5 times, plus a few units so that it can begin.
5. **The new profession.** Its first going wage is the average of the others. Its starting tightness, also as its usual level, is the same as theirs. For 12 months from its first advertised job, `find` (REQ-33) = open jobs / (looking + in training + 1); afterwards it is measured. `lose` is the normal share that leaves until there is a history.
6. **Price.** As for all products (REQ-42, 47).

## 2. The rules for a policy

- **Reskilling, in the test:** from the beginning of the change, training takes half the time, nobody fails, and it is offered after 3 months without work instead of 6. It costs 6 a month for each person in training. The government pays, and **buys product Y with it**, because there is no training firm yet. All these are guesses.
- **Half as good:** training takes three quarters of the time, and half of the failures remain. Same cost a month.
- **The same money:** what reskilling cost in each month is paid in the same month, in equal parts, to people out of work and not in training. No tax on it. It comes on top of the income support.
- **The same money on goods:** the same amount is spent on product Y, with no training (REQ-117).
- **Paid by taxes at once:** the tax on pay is higher by last month's cost divided by last month's pay of all people (REQ-115).
- **A cost is an amount of money in both sets of choices.** The first program scaled it by prices when spending keeps up; that was an error.

## 3. What we found

**Read this table with care** (third review): it holds single years, 8 runs for each row and no ranges, and REQ-169 and 170 no longer allow conclusions from that. It must be run again before anything is concluded. Reskilling alone was run again, with 96 runs: see the [core example](core.md).

X needs 40% less work of A over 5 years. The new product takes a fifth of the extras. All numbers: compared with **no change at all**, in both sets of choices (spec, REQ-130). **People are replaced** by young adults when they reach the end of working life (REQ-129).

| | Jobs, year 10 / 20, points: *spending lags* | *spending keeps up* | The new product in year 10, made / wanted: lags ; keeps up |
|---|---|---|---|
| **No new product** | −3.1 / −2.8 | +2.3 / +2.1 | |
| with reskilling | −3.0 / −2.7 | +1.5 / +1.8 | |
| **No new product, but people spend that much more** | +2.4 / +1.5 | +2.7 / +3.6 | |
| **New product, near skills,** `<NEW MONEY>` 0 | −7.3 / −2.0 | −2.6 / +0.9 | 223/226 ; 243/241 |
| `<NEW MONEY>` 0.5 | −3.4 / +0.2 | +3.0 / +2.1 | 222/223 ; 243/250 |
| `<NEW MONEY>` 1 | +1.4 / +1.8 | +3.6 / +3.8 | 222/223 ; 228/250 |
| 1, with reskilling | +0.6 / +1.0 | +2.8 / +3.3 | 222/225 ; 222/235 |
| **New product, far skills,** `<NEW MONEY>` 1 | +0.5 / +1.4 | +3.6 / +3.6 | 204/208 ; 205/236 |
| with reskilling | +0.9 / +0.8 | +2.5 / +3.2 | 213/218 ; 209/234 |
| with the same money | +0.7 / +1.2 | +3.7 / +3.6 | 202/207 ; 203/237 |

**The same, when nobody is replaced** (only people without a job can learn): the product with far skills was **never made** without reskilling, in both sets. With reskilling it was made in few runs when spending lags (31 of 184 wanted, on average), and never when it keeps up.

### What it says

- **Holds in both sets:** a new product that only replaces other spending gives fewer jobs in year 10 than no new product.
- **Extra spending gives more jobs, also without a new product.** When spending keeps up by itself, no new product is needed for the jobs to return.
- **Who learns the new work? Mostly the young.** With young adults, who choose a profession, the product with far skills is made, without any policy. An earlier version of this page said that reskilling decides whether far skills are used at all. **That is withdrawn:** it came from a model in which nobody is ever young.
- So here reskilling changes the number of jobs after 10 years little, **and can also lower it**. It helps in the first years ([core example](core.md)).

## 4. What is weak

- `<NEW MONEY>` is a pure guess. It is always shown from 0 to 1.
- A young adult can enter any profession at once; the years of study before it are not counted. So new work starts faster than in life.
- People who have a job never learn a new profession.
- How well reskilling works is a guess. It is always shown for several values.
- Training is bought from Y. Once there is a training firm with teachers, it creates other jobs.
- In the test the investors paid after their shopping, and not in step 4.

## 5. Mistakes found on the way

| Mistake | What it had shown | Found by |
|---|---|---|
| The price of a shortage had no limit, and faded only while the shops were nearly full | The new product cost up to twice its cost for 20 years, and new products looked bad for jobs. Now it is at most 1.18 times the cost. **Also the earthquakes of the core** looked much worse than they should: REQ-47 | Two reviewers |
| The program took the new money also when nothing could be bought, and so the other products lost more than the rule says | Fewer jobs in all rows with a new product | The independent rebuild |
| The new firm hired people it could not use, because others were missing | Unemployment far below normal, without the product being made | Claude |
| A firm paid its owners nothing as long as any machine was missing. A growing firm always misses some, so it collected money without end | Fewer and fewer jobs after 15 years: REQ-44 | Claude |
| "The same money" was spread evenly over 20 years, and not paid when the training was | Money seemed to help the poor twice as much as reskilling | Two reviewers |
| The results were calculated with one set of quiet choices | "What brings jobs back is that people spend more" looked like a finding about new products. It was the model's own lean | Three reviewers |
