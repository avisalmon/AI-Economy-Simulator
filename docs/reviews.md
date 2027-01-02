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

## Big review of the whole spec, with the input model: ten reviewers

2027-01-02. Each worked alone, without the conversation behind the spec and without the others' answers. Two had the same general questions. AI models, not human experts. The owner then adopted the recommendations.

| Role | Model | Core | New products, policies | Input model, drivers, trade |
|---|---|---|---|---|
| General | Fable 5.2 | After fixes | After fixes | Not yet |
| General | Opus 5.6 | After fixes | After fixes | Not yet |
| Economist | Fable 5.2 | Approve, one fix | After fixes | Drivers after fixes; trade not yet |
| Accounting, own program | Opus 5.6 | Approve | After fixes | After fixes |
| Stability, own program | Opus 5.6 | Approve | Approve | After fixes |
| Independent rebuild | Opus 5.6 | Approve | After fixes | After fixes |
| Input in practice | Sonnet 5.6 | Approve (input side) | After fixes | Not yet |
| Contradictions and tests | Sonnet 5.6 | After fixes | After fixes | Not yet |
| Software design | Sonnet 5.6 | After fixes | After fixes | Not yet |
| Sceptic, first-time reader | Haiku 5.5 | After fixes | Not yet | Not yet |

### The main finding: why jobs do not come back

Three reviewers found, in different words, that lasting job loss comes from how **we** close the circle of money, and not from technology. REQ-112 and the page about new products gave another reason: missing products and REQ-49. Claude repeated the test in the throwaway program with 1,000 single people, 6 runs each. Not reviewed.

| Unemployment after 20 years, points above no change | All work −20% | X needs 40% less A |
|---|---|---|
| Rules as written | +8.9 | +4.2 |
| People aim at savings of a fixed number of months of income | +5.2 | +0.7 |
| The government buys for fixed money, not fixed units | +5.0 | +2.0 |
| The whole saving reaches the price (`<COMPETITION>` 1) | +2.9 | +1.2 |
| **All three** | **−0.6** | **−2.1** |
| Prices held (`<PRICE PULL>` on), and the whole saving reaches the price | −0.1 | −0.3 |

With all three, 15% more work for everything also ends where it began (−0.1). **Who is hurt did not change:** in year 3 families of A+A did worst, A+B in between, B+B best, in every row. So order can be reported; the level of jobs depends on a choice that was not visible.

### Errors in the draft of the input model

| Error | Found by |
|---|---|
| The adoption formula gives those who join only the average gain, so an industry can adopt AI that makes it poorer | Opus general, accounting, rebuild |
| The margin keeps a saving after AI is no longer used; what people can buy ends with the wrong sign | Accounting, stability |
| What a firm pays for imported AI is missing from cost and profit | Accounting |
| No exports at the start means none ever | Accounting |
| The exchange rate can run away when goods are short, or when the reaction is near 1 | Rebuild, stability |
| `<RATE SPEED>` decides the sign in year 10 | Seven of ten |
| Paying for AI abroad creates jobs by arithmetic; it is not a finding | Economist, rebuild |
| The price of our products abroad stays when AI makes them cheaper here | Economist |
| Learning while working jumps from 22% to 91% | Nine of ten |
| `want_moves` has no target and no formula; "all spend less" cannot be written | Software, input, contradictions |
| Teachers start with any unemployment; the number of children cannot change | Input, accounting |
| Low = half and high = one and a half for every number that is not marked | Software, input, contradictions, Fable general, sceptic |
| A trend in the normal run moves unemployment from 5% to 12% in 20 years (1% less work a year) | Stability |
| Pay can fall by at most about 24%, and rise without such a limit | Stability |

### What they answered to the open questions

| Question | Answer |
|---|---|
| People grow older (Q21) | All ten: earlier than now. Most: before the first study of AI. Fable: in a simple form already in the core, where who retires is replaced by a young adult |
| Length of a run (Q7) | The user's choice. Six: 20 years by default. Three: 10. One: 20 when there is trade |
| Two corrections of the core (Q9) | Eight yes, one after small fixes, one no opinion |
| New products and policies (Q10) | Yes after fixes, except the sceptic |
| 5% for hardship (Q11) | Yes; show how much is missing, and 2% and 10% beside it |
| Settings (Q12) | Good enough to start, not as evidence |
| Technology (Q13) | Yes |
| People replacing machines (Q14) | A slow rule, before anything is said about lasting unemployment |
| Investors (Q17) | Step 4, as written |
| Exchange rate (Q22) | Seven: keep it simple, always show several speeds. Three: postpone trade |
| Who does not adapt (I3) | Nine: the user enters the share |
| Order (Q23) | Different in detail. Nearly all: groups, public services and the library late |

### What was done

Adopted by the owner on the same day. All rules were written into the spec, the input model and the data model; most of those that change numbers were tried in the throwaway program, and the tables of the [core example](core.md), the [new products](extensions.md) and the [input model](input_model.md) were calculated again. **The corrections were not reviewed.**

| Found while correcting | Where |
|---|---|
| *Spending keeps up* passes the history test at 1% a year and fails at 2% | REQ-131, Q26 |
| People who are replaced do much of what retraining did | Core example, section 6 |
| When people are replaced, families close to the edge disappear slowly | Q27 |
| Only people without a job learn a new profession, so when jobs are plenty a new product with far skills is never made | New products, section 3 |

Not followed: removing the library (the owner asked for it), and leaving the exchange rate out (seven of ten would keep it).
