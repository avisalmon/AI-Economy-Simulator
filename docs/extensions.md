# New products, and policies: first test

This page belongs to the two parts that come after the [core](core.md): **policies** (REQ-115 to 117) and **new products with updated skills** (REQ-114). The requirements are in the [spec](spec.md).

- **Status: reviewed by three reviewers, corrected, and run again. Waiting for the owner.** The corrections themselves were not reviewed again.
- Same invented economy as in the core example, 1,000 people, in a throwaway program that is not in the repo. 12 runs for each row.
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

With 0, every coin spent on it is missing at the other products. With 1 it all comes on top, from money that people would have saved. Nobody needs the product to live (necessity 0).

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
3. **Who pays.** While it is young, half of the price of these machines, and wages that its own cash does not cover, are paid by households that have more than `<SPARE MONEY>` (12) months of needs: in proportion to what they have above that, and together at most half of it. They get shares in proportion to what they paid. The rest is a loan, limited only by the bank's capital. What nobody pays is not bought. In the month this belongs to step 4; in the test they paid after their shopping.
4. **Hiring.** C, the profession with the most missing skill, is hired for the whole plan. B is hired, and machines are bought, only for what the people of C can make: for B up to 1.1 times that, for machines up to 1.5 times, plus a few units so that it can begin.
5. **The new profession.** Its first going wage is the average of the others. Its starting tightness, also as its usual level, is the same as theirs. For 12 months from its first advertised job, `find` (REQ-33) = open jobs / (looking + in training + 1); afterwards it is measured. `lose` is the normal share that leaves until there is a history.
6. **Price.** As for all products (REQ-42, 47).

## 2. The rules for a policy

- **Reskilling, in the test:** from the beginning of the change, training takes half the time, nobody fails, and it is offered after 3 months without work instead of 6. It costs 6 a month for each person in training. The government pays, and **buys product Y with it**, because there is no training firm yet. All these are guesses.
- **Half as good:** training takes three quarters of the time, and half of the failures remain. Same cost a month.
- **The same money:** what reskilling cost in each month is paid in the same month, in equal parts, to people out of work and not in training. No tax on it. It comes on top of the income support.

## 3. What we found

X needs 40% less work of A over 5 years. The new product takes a fifth of the extras. All numbers: compared with **no change at all**. Poor families = the 50 that start close to the edge; the last column is the average of 10 years, and more than about 1 point apart is more than luck.

| | With a job, year 10 / 20, points | Unemployment, year 20, points | Poor families in hardship, points |
|---|---|---|---|
| **No new product** | −5.5 / −4.3 | +4.3 | −2.0 |
| with reskilling | −5.1 / −4.2 | +4.2 | −2.4 |
| with the same money | −5.7 / −4.3 | +4.3 | −3.6 |
| **No new product, but people spend that much more** | −0.3 / +1.4 | −1.5 | −3.2 |
| **New product, near skills,** `<NEW MONEY>` 0 | −7.0 / −4.5 | +3.9 | −1.7 |
| `<NEW MONEY>` 0.5 | −3.8 / −1.4 | +0.9 | −2.1 |
| `<NEW MONEY>` 1 | −0.3 / +0.9 | −1.4 | −2.3 |
| 1, with reskilling | 0.0 / +0.6 | −1.2 | −5.2 |
| 1, with the same money | −0.5 / +1.0 | −1.4 | −4.6 |
| **New product, far skills,** `<NEW MONEY>` 1 | −5.2 / −3.4 | +3.3 | −2.0 |
| with reskilling | **−0.6 / +0.3** | −1.1 | −3.6 |
| with reskilling half as good | −5.2 / −3.1 | +3.1 | −1.9 |
| with the same money | −4.9 / −3.1 | +3.1 | −4.8 |

With 20% less work instead of 40%: no new product −2.8 / −2.4; near skills +2.2 / +2.3 with new money and −4.3 / −1.8 without; far skills −2.0 / −0.3, and with reskilling +1.0 / +1.7.

**What reskilling costs and gives back,** 10 years, with a new product and all new money:

| | Near skills | Far skills |
|---|---|---|
| Cost of the training | 11,200 | 16,000 |
| Less paid for benefits and support than without it | 9,100 | 14,500 |
| Tax on wages in year 10, compared with no policy | −0.3 points | −2.0 points |

### How far it can be trusted

Nine settings, 6 runs each: as above; wages that return to their old tightness; savings all kept, or all passed on; the product after 5 years; a tenth or two fifths of the extras; half the work in a unit; only C in a unit. All with `<NEW MONEY>` 1 and 40% less work. This is not the full examination of REQ-111. An independent reviewer also built a second program from the text, before these corrections.

| Statement | Nine settings | Second program |
|---|---|---|
| A new product that only replaces other spending gives fewer jobs in year 10 than no new product | 4 of the 4 examined | Same direction |
| With near skills and new spending, more people have a job in year 20 than with no new product | 9 of 9 (the no-product run was repeated where a setting changes it) | Same |
| With far skills, reskilling gives more jobs in year 10 | 9 of 9 | Same |
| With near skills, reskilling gives more jobs in year 10 | 5 of 9: **undetermined** | More |
| With far skills and **no** reskilling, the product is never really made | 7 of 9 | In 15 of 24 runs: **undetermined** |
| The same money helps the poor more than reskilling | With near skills 4 of 9: **undetermined** | Less |

### What it says

- **What brings jobs back is that people spend more, not that the product is new.** The same extra spending without a new product did about the same, in all 4 settings examined. A new product that only replaces others gives fewer jobs for many years. So the question behind "will new products save us?" is: *will people spend what they would have saved?* In the model that is a guess of the user.
- **Reskilling decides whether far skills are used at all.** Without it the new product was hardly made. With it, jobs came back. But **reskilling half as good did nothing for jobs**: there seems to be a threshold, and we do not know where a real programme stands.
- **When the new skills are near, people learn anyway,** and reskilling adds little to the number of jobs.
- **Lasting job loss is no longer built into the model.** In the core it was (REQ-112). That is all we may say about unemployment: how it ends depends on assumptions, above all on `<NEW MONEY>`, and REQ-49 is still off. **Undetermined.**

## 4. What is weak

- `<NEW MONEY>` is a pure guess, and it decides the result. It must always be shown from 0 to 1. With 1, people save less for 20 years; we did not check how long a real household could.
- How well reskilling works is a guess, and there is a threshold in it. It must always be shown for several values.
- The government has lower debt in the runs with more jobs, and then lowers its taxes. Part of the good result comes from there.
- Training is bought from Y. Once there is a training firm with teachers, it creates other jobs.
- Nobody enters work or retires, and firms do not use more people when pay falls (REQ-49).

## 5. Mistakes found on the way

| Mistake | What it had shown | Found by |
|---|---|---|
| The price of a shortage had no limit, and faded only while the shops were nearly full | The new product cost up to twice its cost for 20 years, and new products looked bad for jobs. Now it is at most 1.18 times the cost. **Also the earthquakes of the core** looked much worse than they should: REQ-47 | Two reviewers |
| The program took the new money also when nothing could be bought, and so the other products lost more than the rule says | Fewer jobs in all rows with a new product | The independent rebuild |
| The new firm hired people it could not use, because others were missing | Unemployment far below normal, without the product being made | Claude |
| A firm paid its owners nothing as long as any machine was missing. A growing firm always misses some, so it collected money without end | Fewer and fewer jobs after 15 years: REQ-44 | Claude |
| "The same money" was spread evenly over 20 years, and not paid when the training was | Money seemed to help the poor twice as much as reskilling | Two reviewers |
