# Reviews of the spec

## Round 1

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
| Experience has no effect; who is dismissed first | 1, and known before | **Decided by the owner:** a linear scale, a senior costs twice and is worth twice (M27). People are dismissed at random |
| Units and money are mixed in needs | 2 | Accepted: amounts in units, per product |
| "Ends well" is not defined | 1 | Accepted, REQ-86 |
| Write the expectation before the run; switch loops off | 1 | Accepted, REQ-94 and REQ-99 |
| Leave homes, share trading and other countries for later | 6 | Noted, not decided (spec, 1.10a) |
| Remove retraining and new firms from the first version | 1 | **Not accepted:** without them almost no change can end well |
| Postpone the crowd view | 1 | **Not accepted for now:** it shows the idea of the model best |
| The 150 in the walkthrough is miscalculated | 1 | **Checked, not correct:** the arithmetic is right. But part of it came from empty shops, and the text now says so |

## Not solved after round 1

- The full model has never been run. Only a tiny version of the new rules was tested.
- The rules were compared with published models by one reviewer in 12 web calls; that is a beginning.
- Pension amounts, prices of homes and shares, and the amount the government buys still need exact rules.
- There is no full list of settings with units and ranges (REQ-7).

## Rounds 2, 3 and 4

The same ten roles and models each time, without memory of the earlier rounds. In round 2 some reviewers read while the files were changing, and the spec mentioned opinions from round 1, so that round was less independent.

| Role | Round 1 | Round 2 | Round 3 | Round 4 |
|---|---|---|---|---|
| The whole model | 3 | 4 | 4 | 5 |
| Accounting | 4 | 5 | 5.5 | 6 |
| Stability | 4 | 5 | 5 | 5 |
| Labour market | 5 | 5 | 6 | 5 |
| Existing models | 5 | 6 | 7 | 7 |
| Software design | 4 | 4 | 4 | 5 |
| Testing and contradictions | 4 | 4 | 4 | 5 |
| Household behaviour | 4 | 5 | 5 | 6 |
| Sceptic | 4 | 3 | 4 | 4 |
| **Average, ready to build** | **4.1** | **4.6** | **4.9** | **5.3** |
| User experience, clarity only | 6 | 6 | 6 | 5 |

| Main finding | Round | What was done |
|---|---|---|
| The rules decide the ending in advance | 2, 3 | Endings are free; both directions are tested, REQ-77 |
| The start depends on a guess | 3 | It is calculated (data model, 5a) |
| Wages fall during a shortage; leaving hides dismissals | 3 | Tightness between 0 and 1; fewer leave in bad times, REQ-35 and 37 |
| Two professions make endless waves | 4 | Slower, smoothed wages; tested with two professions |
| Hiring can stop for good | 4 | A floor for normal movement, REQ-37 |
| A lasting new level of unemployment is impossible | 4 | `<HOLD>` 0 in the normal run |
| The bank empties out | 4 | A normal loan for firms, REQ-50 |
| Our own 20% limit forbids an answer | 4 | It applies before the change, not after, REQ-89 |
| Only the government brings jobs back | 4 | **Owner:** the government does not react at all. Firms that use more people when pay falls are a later option (M38) |
| Pay should fall more slowly than it rises | 4 | **Not accepted by the owner** |
| The core is not defined | 3, 4 | Spec, 1.10a, agreed by the owner |

## The core alone: five reviewers

Asked with the owner's standard: good enough to estimate the influence of changes and shocks, not an accurate copy of the world. The scores cannot be compared with the rounds above, because the question was different.

| Role | Good enough | Ready to build |
|---|---|---|
| The whole model | 6 | 5 |
| Accounting, with a blind recalculation: 12 of 12 numbers the same | | 7 |
| Labour market | 6 | 5 |
| Testing and contradictions | | 6 |
| Software design | | 4 |

| Main finding | What was done |
|---|---|
| Averages only; nothing says how to get whole people | REQ-31, and the example with 1,000 single people |
| People who stop looking hide a slump | Off in the core, REQ-32 |
| Long training looks like a reward; who moves never gains experience | REQ-33, 38 |
| Income support at 100% hides all hardship | 0.7, and hardship before the change is not counted |
| Owners gain from an earthquake for years | The price of a shortage fades, REQ-47 |
| Retraining has no seller, and the example has no skills | Only time in the core; skills added |
| The direction of unemployment after technology is built in | It is not a conclusion, REQ-112 |
| Nothing tests "good enough" | REQ-111 |
| Homes, rent, retired people can wait | **Owner agreed:** out of the core |

## Final check of the core: three reviewers

Asked only for real errors, and for a recommendation. All three: **approve after the fixes.**

| Role | Result |
|---|---|
| The whole model | The rules are sound. The results for half of the machines were wrong |
| Independent rebuild from the written rules | The same numbers with averages, and the same order of who is hurt with 1,000 single people |
| Text and tests | Recomputed nearly all tables: correct |

| Error | What was done |
|---|---|
| The price formula did not say which part of the margin it changes | REQ-42, 47 |
| Hardship was defined twice | REQ-25 |
| The test program did not count missing **goods** as hardship, so a larger earthquake looked milder | Program corrected, all changes run again with 30 runs, core example section 6 |
| `Share filled` could drift, because jobs a firm no longer needed counted as empty | REQ-31 |
| The tests did not say how to run them, and their limits were too tight | Core example, section 7 |
| Smaller gaps: interest, training, dismissal, loans of firms | REQ-20, 31, 34, 46, 50, 113 |

The corrections themselves were not reviewed again.

## New products and policies: three reviewers

They read the rules of REQ-114 to 117, the first test, and the corrected sentence in REQ-44.

| Role | Model | Recommendation |
|---|---|---|
| The whole model | Fable 5.2 | Approve after fixes |
| Independent rebuild from the written rules | Opus 5.6 | Approve after fixes |
| Text, tests and fairness | Sonnet 5.6 | Not yet |

| Main finding | What was done |
|---|---|
| The price of a shortage has no limit | REQ-47 corrected, **also for the core**; all its changes run again |
| The program did not follow the rule for new money | Program corrected, rule written as a formula, and a row added: more spending without a new product |
| The results for unemployment were stated too strongly | Withdrawn. Only: lasting job loss is no longer built in |
| "The same money helps the poor twice as much" did not hold in the rebuild | Same amount in the same month; now undetermined |
| Hidden guesses: hiring when nobody is trained yet, when "no history" ends, the starting tightness of a new profession | Written, extensions section 1 |
| Reskilling was shown for one guess only | A second value: half as good did nothing for jobs |
| Costs and who pays were not shown | Extensions section 3 |
| REQ-45 and REQ-114 contradicted the new rules | Corrected |

After the corrections the two programs agree on the direction in most rows. They still differ in size, and on how often a product with far skills starts without reskilling. The corrections were not reviewed again.
