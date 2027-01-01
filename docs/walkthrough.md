# Walking three families through a change

A hand-sized example to test the [data model](data_model.md) before it is approved. **All numbers are invented.** It was made before the reviews, and does not follow the later rules: here working hours are cut for everybody, prices and wages are
fixed, and when goods are short needs come first and extras are shared. It was worked out with a throwaway
calculation, which is not part of the simulator and is not in the repo. It is far simpler than the model: one product, one firm, fixed prices, no
loans, no shares traded, no retraining, caution off.

## The little economy

| Family | Adults | Needs per month | Savings |
|---|---|---|---|
| 1 | one in profession A, one in B | 14 | 24 |
| 2 | both in A | 14 | 24 |
| 3 | both in B | 14 | 24 |

- Each adult earns 10 a month and pays 10% tax, so each family receives 18.
- Spending follows the spending profile: needs + half of what is left + 1/12 of savings = 14 + 2 + 2 = 18.
- The government collects 6 and buys for 6. The firm sells 54 to families and 6 to the government, and pays 60 in wages.

**With no change, nothing moves for 240 months.** The starting point was built to be balanced, so this shows that it is consistent. It does not show that the
economy returns there after a push.

## The change

In month 1 the product stops needing any hours of profession A. All three people in A lose their jobs, and receive half of their wage as unemployment benefit.
The firm's profit is taxed at 30%, and the rest goes to its owners a month later. At most 60 units can be made with the people who are left.

### Case 1: family 3 owns the firm

| Month | Income 1 | Income 2 | Income 3 | Spends 1 | Spends 2 | Spends 3 | Savings 1 | Savings 2 | Savings 3 | Firm sells | Government debt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| before | 18 | 18 | 18 | 18 | 18 | 18 | 24 | 24 | 24 | 60 | 102 |
| 1 | 14.0 | 10.0 | 18.0 | 16.0 | 14.0 | 18.0 | 22.0 | 20.0 | 24.0 | 54.0 | 120.0 |
| 2 | 12.2 | 10.0 | 31.2 | 14.0 | 14.0 | 20.0 | 20.2 | 16.0 | 35.2 | 54.0 | 131.4 |
| 3 | 13.8 | 10.0 | 38.6 | 14.0 | 14.0 | 24.6 | 20.0 | 12.0 | 49.2 | 58.6 | 140.5 |
| 4 | 14.0 | 10.0 | 38.5 | 15.1 | 14.0 | 24.9 | 18.9 | 8.0 | 62.8 | 60.0 | 149.7 |
| 6 | 14.0 | 10.0 | 39.0 | 14.9 | 14.0 | 25.1 | 17.0 | 0.0 | 90.7 | 60.0 | 167.7 |
| 7 | 14.0 | 10.0 | 39.0 | 15.1 | 10.0 | 28.9 | 16.0 | 0.0 | 100.7 | 60.0 | 176.7 |
| 9 | 14.0 | 10.0 | 39.0 | 14.9 | 10.0 | 29.1 | 14.1 | 0.0 | 120.5 | 60.0 | 194.7 |
| 12 | 14.0 | 10.0 | 39.0 | 14.7 | 10.0 | 29.3 | 11.9 | 0.0 | 149.7 | 60.0 | 221.7 |

- **Family 1** (A and B) loses income but is carried by the other wage. Its savings fall slowly.
- **Family 2** (A and A) uses up its savings in month 6. From month 7 it cannot cover its needs: 10 instead of 14. This is the real hardship of the model.
- **Family 3** (B and B, owner) did nothing different, and its savings go from 24 to 150 in a year. **Not all of this is saving by choice:** there were not enough goods to buy, and prices were fixed. By the
  spending rule alone it would have reached about 105.

### Case 2: the three families own the firm equally

| Month | Income 1 | Income 2 | Income 3 | Spends 1 | Spends 2 | Spends 3 | Savings 1 | Savings 2 | Savings 3 | Firm sells | Government debt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| before | 18 | 18 | 18 | 18 | 18 | 18 | 24 | 24 | 24 | 60 | 102 |
| 1 | 14.0 | 10.0 | 18.0 | 16.0 | 14.0 | 18.0 | 22.0 | 20.0 | 24.0 | 54.0 | 120.0 |
| 2 | 17.8 | 15.6 | 20.0 | 16.0 | 15.3 | 16.7 | 23.8 | 20.3 | 27.3 | 54.0 | 131.4 |
| 3 | 20.9 | 17.0 | 24.8 | 17.7 | 16.2 | 19.3 | 26.9 | 21.1 | 32.8 | 59.2 | 140.4 |
| 4 | 20.9 | 16.9 | 24.9 | 18.0 | 16.3 | 19.7 | 29.9 | 21.7 | 38.0 | 60.0 | 149.6 |
| 6 | 21.0 | 17.0 | 25.0 | 18.0 | 16.2 | 19.8 | 35.9 | 23.4 | 48.3 | 60.0 | 167.6 |
| 7 | 21.0 | 17.0 | 25.0 | 18.0 | 16.1 | 19.9 | 38.9 | 24.2 | 53.5 | 60.0 | 176.6 |
| 9 | 21.0 | 17.0 | 25.0 | 18.0 | 16.1 | 19.9 | 44.9 | 26.1 | 63.6 | 60.0 | 194.6 |
| 12 | 21.0 | 17.0 | 25.0 | 18.0 | 16.0 | 20.0 | 53.9 | 29.1 | 78.6 | 60.0 | 221.6 |

Same jobs lost, same production, same government. Nobody is in hardship, and every family ends the year with more savings than before.

**In this example, who owns the firm matters more than who lost the job.** That is a result of this small example and its assumptions, not a fact
about the world.

## The balance

Every month, all the money in families' and the firm's accounts equals what the government owes the bank. It held to the last digit in every month of both cases.

## What the walk found missing in the model

The first attempt passed the money check, and was still nonsense.

| # | What went wrong | What was added to the model |
|---|---|---|
| 1 | The firm sold goods it had never made. Money balanced, things did not | The balance check covers **things** too: goods sold cannot exceed goods in stock |
| 2 | Three people produced what needs five | Nobody works more than full time; production is limited by people and machines |
| 3 | People wanted to buy more than existed, for months, and nothing happened, because prices were fixed | A price rule (M26) |
| 4 | Government debt grew by about 9 every month, forever. The economy is **not stable** after the change | A rule for what the government does when its debt grows (M25) |
