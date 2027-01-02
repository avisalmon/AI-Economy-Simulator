# New products, and policies: first test

This page belongs to the two parts that come after the [core](core.md): **policies** (REQ-115 to 117) and **new products with updated skills** (REQ-114). The requirements are in the [spec](spec.md).

- **Status: rules proposed and tried by Claude. Not reviewed, and not approved.**
- Same invented economy as in the core example, 1,000 people, in a throwaway program that is not in the repo. 12 runs each. With the new product switched off it gives exactly the numbers of the core.
- **Nothing here is a forecast.** Look at directions and comparisons, not at sizes.

## 1. The rules for a new product

**Where does the money come from?** This is the question that decides most. The user sets two numbers:

| | Meaning |
|---|---|
| Share of the extras | How much of what people spend beyond needs goes to the new product, reached slowly over some months |
| `<NEW MONEY>` | From 0 to 1. With 0 every coin spent on it is missing at the other products. With 1 it all comes on top, from money that people would have saved |

**Who makes it.** One new firm. It needs a profession that is new, or an old one with updated skills. In the test:

| Profession | Skill 1 | Skill 2 | Skill 3 | Missing for A | Missing for B |
|---|---|---|---|---|---|
| A | 0.8 | 0.3 | 0 | | 0.5 |
| B | 0.3 | 0.8 | 0 | 0.5 | |
| C, **near**: an updated A | 0.7 | 0.3 | 0.3 | 0.3 | 0.7 |
| C, **far** | 0.3 | 0.3 | 0.8 | 0.8 | 0.8 |

**How it starts**

1. Expected demand is what people want to buy, also while the shops are still empty. What they cannot buy goes to the other products; only the new money stays saved.
2. While it is young (5 years) the firm may buy 1/12 of its missing machines a month.
3. Half of these machines, and the first wages, are paid by households that have more than `<SPARE MONEY>` months of needs, for shares in the new firm. The rest is a loan.
4. It hires other people, and buys machines, only as fast as its scarcest profession allows.
5. A person looks at the new profession like at any other (REQ-33). As long as it has no history, `find` = open jobs / (looking + in training + 1).
6. Its price follows the same rules as all prices.

## 2. What we found

X needs less work of A over 5 years. The new product appears after 2 years and takes a fifth of the extras. *With a job* = share of adults, compared with no change at all, in points.

| | 40% less work: with a job, year 10 / 20 | 20% less work: with a job, year 10 / 20 |
|---|---|---|
| No new product | −5.6 / −4.3 | −2.8 / −2.4 |
| New product, no new money | −8.6 / −6.8 | −5.9 / −3.8 |
| New product, all new money, near skills | −3.8 / −3.3 | −1.6 / −1.2 |
| The same, and investing in reskilling | −4.1 / −2.4 | −2.0 / **−0.3** |
| New product, all new money, **far** skills | −5.4 / −6.4 | −2.8 / −3.6 |
| The same, and investing in reskilling | **−1.6 / −2.8** | **−0.7 / −0.7** |

- **A new product does not save jobs by being new.** If people only buy it instead of other things, there are even fewer jobs for many years. It helps when people spend more than before.
- **Reskilling creates few jobs when there is nothing new to learn for** (−5.6 to −5.3 in year 10). **It matters most when the new work needs skills that few people have:** then the product cannot even be made without trained people.
- **Giving the same money to people out of work** hardly changes the number of jobs, but helps the poor about twice as much: 7 to 8 points less hardship among the poor families, against 3 to 4 with reskilling.
- **Will it cause unemployment?** When much work is saved, unemployment stayed higher in every run. When less is saved, and a new product brings new spending, and people are trained, it was back to normal after 20 years, and a little lower in 8 of 12 runs. So the answer is now a real "it depends", and it names on what.

## 3. What is weak

- **The price of the new product stays high,** in the test often twice its cost, because it is scarce for many years. It is not clear whether that is sensible or caused by our rule, and it lowers the number of jobs.
- `<NEW MONEY>` is a pure guess, and it decides the result. It must always be shown from 0 to 1.
- How well reskilling works is a guess: half the time, nobody fails, 6 a month for each person.
- With far skills and no reskilling, many people are in training at the same time, and only few find work in it.
- Firms still do not use more people when pay falls (REQ-49), and nobody enters work or retires.
- In all these runs the new product takes a fifth of the extras. With two fifths and no new money, jobs fell more.

## 4. Mistakes found on the way

| Mistake | What it had shown |
|---|---|
| The new firm hired people it could not use, because others were missing | Unemployment fell far below normal, without the product being made |
| A firm paid its owners nothing as long as any machine was missing. A growing firm always misses some, so it collected money without end | Fewer and fewer jobs after 15 years. Corrected in REQ-44: it keeps only what the missing machines cost. The earthquake in the core gave nearly the same result after the correction, in one run of each size |
