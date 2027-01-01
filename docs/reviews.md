# Ten reviews of the spec

Date: 2027-01-01. Ten independent reviewers, each with a different role, on four AI models. They only read; this is a summary, not their full text. They are AI models, not human experts.

| Role | Model | Ready to build, 0-10 |
|---|---|---|
| The whole model | Fable 5.2 | 3 |
| Accounting | Opus 5.6 | 4 |
| Stability | Opus 5.6 | 4 |
| Labour market | Opus 5.6 | 5 |
| Existing models | Sonnet 5.6 | 5 |
| Software design | Sonnet 5.6 | 4 |
| Testing and contradictions | Sonnet 5.6 | 4 |
| Household behaviour | Haiku 5.5 | 4 |
| Sceptic: is it too big? | Haiku 5.5 | 4 (7 for a smaller version) |
| User experience | Haiku 5.5 | 6, for clarity only |

## What was done with the comments

| Comment | Found by | Decision |
|---|---|---|
| Nobody says which firm a buyer buys from | 3 | **Solved by the owner:** one firm stands for its whole industry |
| Wages and prices have no resting point | 2 | Accepted; the experiment was repeated, and a new rule with an anchor was tested |
| Nobody changes jobs in calm times | 2 | Accepted, REQ-37 |
| Loans come after the wages are due | 3 | Accepted, new order of events |
| One random stream makes the comparison unfair | 3 | Accepted, REQ-72 |
| Cash is trapped in firms | 2 | Accepted, REQ-44 |
| The debt rule may decide the ending | 2 | Accepted: always examined, REQ-93. **Still a real risk** |
| The ledger cannot describe a loan or a loss | 2 | Accepted |
| Loan payments are not in the household's budget | 1 | Accepted, REQ-28 |
| Spending jumps where income meets needs | 2 | Accepted, REQ-21 |
| Bank capital and rescue are undefined | 1 | Accepted |
| A new profession stops all production | 1 | Accepted: recipes, REQ-48 |
| One skill number against a list of required skills | 3 | Accepted: a level per skill |
| Experience has no effect; who is dismissed first | 1, and known before | **Decided by the owner:** a linear scale, a senior costs twice and is worth twice (M27). The order of dismissal is a setting |
| Units and money are mixed in needs | 2 | Accepted: amounts in units, per product |
| "Ends well" is not defined | 1 | Accepted, REQ-86 |
| Write the expectation before the run; switch loops off | 1 | Accepted, REQ-94 and REQ-99 |
| Leave homes, share trading and other countries for later | 6 | Noted, not decided (spec, 1.10a) |
| Remove retraining and new firms from the first version | 1 | **Not accepted:** without them almost no change can end well |
| Postpone the crowd view | 1 | **Not accepted for now:** it shows the idea of the model best |
| The 150 in the walkthrough is miscalculated | 1 | **Checked, not correct:** the arithmetic is right. But part of it came from empty shops, and the text now says so |

## Not solved yet

- The full model has never been run. Only a tiny version of the new rules was tested.
- The rules were compared with published models by one reviewer in 12 web calls; that is a beginning.
- Pension amounts, prices of homes and shares, and the amount the government buys still need exact rules.
- There is no full list of settings with units and ranges (REQ-7).
