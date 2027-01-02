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
| The history test failed at 2% a year, because firms bought machines too slowly. Solved | REQ-131 |
| People who are replaced do much of what retraining did, and learn the new work too | Core example, section 6; new products, section 3 |
| When people are replaced, poor families disappeared slowly. Solved | REQ-129 |

Not followed: removing the library (the owner asked for it), and leaving the exchange rate out (seven of ten would keep it).

## The screens and the look: five designers

2027-01-02, asked for by the owner. Five agents, each a designer with another specialty, who did not see each other's work: information design, user experience, graphic design, museum exhibits and serious games, product design with accessibility. Each read chapters 1.13 and 1.13a, looked at all screens and the 12 styles, and drew two new ones. **They are not real people, and nobody outside has tried the screens.**

### Where all five agree

| What they said | Status |
|---|---|
| **The average hides the people who are hurt.** Trends says that families with both in A "gain least", +5% in year 5. In one run, in the same year, 45 of these 165 families have somebody out of work or are short of needs; at the start 15 | New numbers below; proposed for 1.13 |
| **"Undetermined" is small print,** and one set of choices is already switched on. People believe the picture, not the note. Draw both sets together | Proposed for 1.13 |
| **The mix has too many styles.** One identity for the whole tool | Proposed for 1.13a |
| The living sentence stays, on every screen. The metro map goes: it claims causes that were not tested, and its heights mean nothing. The plain list of "why" is better. The waveform viewer is only for the builder | Proposed for 1.13a |
| The town at night is not the frame. Trouble is dark on dark. Four would keep it for People, repaired | Proposed for 1.13a |
| Best: living sentence, picture statistics, town (for its idea). Worst: cut paper; for four of them also the pond | |

### Scores of the 12 styles

Average of the five, 0 to 10.

| Style | At a glance | True | Remembered | All |
|---|---|---|---|---|
| 1 Living sentence | 9.2 | 7.4 | 7.4 | **8.0** |
| 5 Picture statistics | 9.0 | 7.6 | 6.8 | **7.8** |
| 3 Town at night | 7.6 | 5.2 | 8.6 | **7.1** |
| 6 Instrument | 5.2 | 7.0 | 6.4 | 6.2 |
| 7 Trail map | 6.6 | 6.0 | 5.6 | 6.1 |
| 10 Garden | 6.6 | 5.2 | 6.6 | 6.1 |
| 8 Metro map | 6.6 | 4.0 | 7.2 | 5.9 |
| 11 Waveform viewer | 3.4 | 7.4 | 6.0 | 5.6 |
| 12 Board game | 5.4 | 4.8 | 6.4 | 5.5 |
| 2 Water machine | 5.4 | 3.0 | 6.8 | 5.1 |
| 4 Stone in the pond | 2.8 | 3.2 | 6.6 | 4.2 |
| 9 Cut paper | 4.0 | 2.0 | 6.0 | 4.0 |

### The first 12 styles, and the first proposal

One screen, the same run, at year 5: [22 looks for one screen](https://claude.ai/artifact/ToNEYpDsFVtchW8sogPrzi) (private to the owner).

![Twelve styles of the same screen](images/looks-1-12.jpg)

*Left to right, top to bottom: 1 to 12.* What Claude thought of them before the designers read it:

| # | Style | What it shows best | Weak at |
|---|---|---|---|
| 1 | The living sentence | The finding, for everybody | Many measures at once |
| 2 | The water machine | That things hang together. After the real machine of 1949 | Water suggests that one's gain is another's loss, which is not always so |
| 3 | The town at night | That these are families, and where trouble is | Exact trends |
| 4 | The stone in the pond | That a change spreads, and then settles | Reading a value |
| 5 | Picture statistics | How many people moved, in whole people | Small changes: one figure is ten people |
| 6 | The instrument | Setting things, and trying again | Takes much room; a needle has no history |
| 7 | The trail map | Three groups that part and meet again | The hills around it mean nothing |
| 8 | The metro map | What led to what | Sizes. And it is drawn by hand for one story, so a program must learn to lay it out |
| 9 | Cut paper | Mood, for an opening page | Layers that cover each other are hard to compare |
| 10 | The garden | Growth of each group, year by year | Flowers are a light tone for a hard subject |
| 11 | The waveform viewer | Exact comparison of many measures; "undetermined" as an X | Strangers to electronics |
| 12 | The board game | That one has a move to make | Feels like play with people's lives |

Claude proposed a mix: town at night as the frame, living sentence on top, metro map for "why", waveform viewer for the builder. All five designers were against it. Claude then proposed 21, the quilt, for the whole tool, with 15 for Trends.
**The owner chose 15, two sheets, for everything.**

### The ten new designs

![Ten new styles of the same screen](images/looks-13-22.jpg)

*Left to right, top to bottom: 13 to 22. Each row is one designer.*

| # | Design | Idea | The designer says it is weak at |
|---|---|---|---|
| 13 | Turned by two hands | Each group is a clay body that grows with the years. Each half is shaped by one set, so a lopsided body means they disagree | Time goes upwards; no range over the runs |
| 14 | One cloth, a hundred threads | A thread is one adult of 100; loose means no job. A colored thread is 1% more to buy | Small changes; more than four groups |
| 15 | **Two sheets** | Each set is a sheet of paper. One rolls the upper back, and the gap between the lines is "undetermined" | Hides half of each sheet; may be read as before and after |
| 16 | A fan of years | Each year is a card. The thumb opens one; year 10 is torn in two | Comparing far years; ten professions |
| 17 | Tall letters | AA, AB, BB are as tall as what these families can buy. JOB hangs under the line | Loud; small values |
| 18 | The tiled wall | A family is a tile. Where somebody is out of work it turns, and the pattern breaks | Ten professions; can shimmer |
| 19 | The tilted rods | Each year is a hanging rod; an unequal year tilts | Shows one pair of professions at a time |
| 20 | The cloth | The workers are threads. The loss of work is seen moving from A to B | Much to read; what families can buy is small |
| 21 | **The quilt** | A patch is one family, with half a patch for each adult. The cloth is the profession, trouble is the brightest mark. Drawn also with ten professions | Exact trends; busy |
| 22 | The long receipt | What a family can buy is the length of its receipt, from a true zero | About buying, not about people |

Three of the five came to cloth or sewing without knowing of each other.

### What only one or two said, and is worth keeping

| Point | Who | Status |
|---|---|---|
| The steps are 5 Compare, 6 How sure, but the chapter wants doubt before choice. Swap them | Information | Right. Proposed |
| Both in A is a group fixed when the change begins, and some leave A. Say so. Do they catch up only because they left? | Information, museum | Calculated below: no |
| The guess should be a choice, not free text; otherwise it cannot stand beside the finding | UX, museum | Proposed |
| Home needs the questions of ordinary people, and a finished experiment should open at Trends, in the year that the title speaks of | UX | Proposed |
| One color means "you can move this" and nothing else | UX | Proposed |
| The set of choices has four names: save, spending, sets, rules | UX | Right. One name is needed |
| Somebody who lost his job will open this. Say on Home: "This cannot tell you about your own job" | UX, accessibility | Proposed |
| Real names such as "Programmers" turn an invented economy into a forecast. Neutral names until there is real data | Accessibility | For the owner: the example with real names was his wish |
| A cropped picture loses "invented economy". Put it into the finding | Graphic | Proposed |
| Nothing shows who receives the profit: the margin goes from 12% to 28% | Museum | Proposed: families by what they own |
| Ten professions make 55 kinds of family | Accessibility | Show both in it, one in it, none in it: always three |
| In gray, the night colors of A and B are the same (contrast 1.01). Nunito has no Hebrew letters | Accessibility | Right; the note in 1.13a is corrected |
| Try one ugly page inside Streamlit before choosing a style | Accessibility | Agrees with Q28 |

### New numbers they asked for

Calculated with the throwaway program: X needs 40% less work of A over 5 years, people replaced, 16 runs in each set. Each family is compared with itself in the run without the change. **Less / more** = by over 5%. Not reviewed.

| | Year | Both in A: less / more | A and B: less / more | Both in B: less / more |
|---|---|---|---|---|
| Spending lags | 3 | **19%** / 24% | 7% / 82% | 2% / 96% |
| | 5 | **15%** / 57% | 6% / 87% | 1% / 96% |
| | 10 | 3% / 92% | 4% / 92% | 3% / 92% |
| Spending keeps up | 3 | **9%** / 31% | 2% / 93% | 1% / 99% |
| | 5 | **8%** / 59% | 1% / 97% | 0% / 100% |
| | 10 | 0% / 99% | 0% / 99% | 0% / 99% |

- So there are losers, and the average does hide them: in year 3 about one in five families with both in A can buy clearly less. By year 10 hardly any.
- **They do not catch up only because they left A.** In *spending lags*, 46% of these families have by year 10 somebody who is no longer in A (moved, or replaced by a young person who chose B). Those who stayed gained more: +20% against +14%. In year 5 it is the other way round: +4% against +9%.

### Faults that were corrected at once

- World showed 188, 124 and 188 families and People 165, 169 and 166, without a word. The first is the start, the second the month in which the change begins. World now says both.
- "Why" said that the price falls by 19% in year 5. It is 19.65%, so 20% everywhere. It also said "most families can buy more", which was not known then; it now says "on average".
- In the waveform viewer a signal fell back to 0 after year 5, as if the change had ended.

## The screens in the chosen style: six outside reviewers

2027-01-02. Six AI reviewers on different models, none of whom had seen the tool. They are not people, and this does not replace the test with five people (REQ-149). Each looked at the pictures first, wrote down what he understood, and only then read the chapters. Each judged the experience and the graphics with equal weight.
*The "visitor" read the chapters before the pictures by mistake, so his first impressions count less.*

| Reviewer | Experience | Graphics |
|---|---|---|
| Experience designer | 6 | 6 |
| Art director | 5 | 6 |
| Editor of charts at a newspaper | 6 | 6 |
| Accessibility and phones | 6 | 6 |
| Curious visitor | 6 | 8 |
| Policy analyst, skeptic | 5 | 6 |
| **Average** | **5.7** | **6.3** |

**What they want to keep:** the order guess, finding, why, people, doubt, help; the finding as the title; "undetermined" in its striped box; how many lose beside each average; a color and a kind of line for each group.

### What was wrong, and what was done

| What they found | How many | What was done |
|---|---|---|
| **The rolled sheet reads as time:** light is "before", dark is "later". At rest the roll also hid year 10, the year in the title | 6 of 6 | The sheet rolls upward, and starts whole |
| **People compared groups from two worlds:** two groups on sheet 1 and the third on sheet 2, so families in B looked safer than they are (3 with somebody out of work instead of 13). Checked in the data: true | 2 | One sheet at a time, a table with both, and "no change" |
| The dark purple means sheet 2, the steps, the buttons and a panel | 4 | Only sheet 2 |
| The style lives on two screens, the rest are cards | 5 | Sheets under Why and One family, both sheets marked on How sure. *Partly: the input screens are still forms, and should be* |
| Touching the chart anywhere moved the sheet | 3 | Only the handle moves the sheet; the chart moves the year |
| The striped bar looked like the loss against no change | 4 | Stripes between two lines that carry their names |
| Compare: is minus good or bad? | 6 | Words and units. The title now says that the help is small by year 20 |
| How sure contradicts Trends, and does not name its sheet; "the test passes" is not understood | 4 | Both sheets on the scale, a sentence on why one guess alone does not reach sheet 2, plain words |
| "Invented, not a forecast" is the smallest text | 2 | Bold, on every screen, and inside the charts |
| No page to save, and a cut-out picture loses its warning | 1 | The page is drawn |
| The form with AI looks like a forecast | 2 | The title says that it is invented and was not run |
| The phone has no steps and no legend, and the handle covers a title | 4 | Corrected on Trends |
| Screens without a way on | 1 | A button to the next question |
| The guess is asked twice | 1 | Once |

### Not done

- A policy form, and adding a profession (the policy analyst cannot build his own case yet).
- Sheet 2 on Why and One family; People and How sure on a phone.
- A table for a screen reader behind each picture; letters that do not shrink with the picture.
- One said to sort the families by state, so that one sees amounts. Not done: the table gives the numbers, and a family should keep its place from year to year.

Done afterwards, not reviewed: the policy form, chance on Compare and the explained debt, and sheet 2 on Why and One family.

The corrected screens were not reviewed again.

## The third cycle: eight reviewers on the whole

2027-01-02. Eight AI reviewers, each with one job, on the spec, the screens and the numbers. They are not people. The owner had asked for another cycle and for no more questions, so what follows was decided by Claude.

| Reviewer | Scores |
|---|---|
| Designer | Experience 6, graphics 7 |
| Economist | Model definition 6, policy conclusions 4 |
| Statistician, with 96 new runs of his own | Correct numbers 8, reading of them 6 |
| Software architect | Completeness 6, consistency 5 |
| Data engineer | Entering data by a program: idea 6, definition 3 |
| Skeptical journalist | Documents 7, screens 4 |
| Curious visitor | No score |
| Product lead | Fit to the goal 7, readiness 4 |

**Together they say:** the core and its first steps can be planned after corrections. Conclusions about policies were not ready. Entering data by a program is not ready to be planned. **Nobody read the upward roll as time**, which was the main fault of the cycle before.

### What was wrong, and what was done

| What they found | Who | What was done |
|---|---|---|
| **"Reskilling helps jobs for ten years, on both sheets" holds only for perfect training.** Half as good, it does not on sheet 2 | Economist, skeptic, designer | New title, a column *half as good*, and REQ-116: a title may say only what holds for both |
| **On sheet 2 reskilling later costs jobs.** We had called it "no clear difference" | Statistician | Confirmed with 96 runs: −0.30 ± 0.07 points in years 10 to 20. Said on the screen and in the core example |
| "Reskilling lowers the debt" comes from sheet 1, not from reskilling | Economist | Withdrawn |
| Much of the early gain on sheet 1 is the spending, not the training | Economist | A new comparison: the same money on goods (REQ-117) |
| Compare hides who loses | Designer, economist | What each kind of family can buy, and a box *Who gains less* |
| **Program error:** on sheet 2 *the same money* was about a fifth more | Economist, statistician | Corrected, all policies run again |
| The history test looks in one direction; sheet 2 fails the other way | Economist | REQ-131. At the speed of our example neither sheet passes, so jobs are *undetermined* |
| "The truth lies between the two" has no support; single guesses lead outside | Economist, skeptic | Removed; How sure shows both sheets, and what leads beyond them |
| Jobs were judged by year 10 alone, against our own rule | Statistician, architect, skeptic | Years 5 to 10 on all screens; REQ-86 |
| *Could be chance* measures how many runs were made | Statistician | Three words: clear, too small to matter, not known yet (REQ-169) |
| Poor families: three children on the screen, five dependants in the runs, and no explanation | Skeptic | Corrected and explained on Compare |
| A cut-out picture loses "invented" | Skeptic | The words stand inside the pictures |
| A half-rolled sheet covers curves and mixes the sheets on People | Designer | The label is on the roll; People snaps to one sheet |
| The time slider differs between Trends and People | Designer | The same 20 years |
| A simple change had two different curves; changes with an end, policies and learning ability had no form | Architect | [Input model](input_model.md) |
| The number of runs contradicts itself | Architect | 2,400 runs (REQ-88) |
| No list of the first version | Architect | Spec, 1.10a |
| **The sender of a number decides how much it is believed** | Data engineer | The tool decides, after it looked the number up in its source (REQ-171) |
| A record does not say what was measured, when, or of what | Data engineer | New form of a record; REQ-172 to 174, 177 |
| "Not a forecast" would disappear with the first real number | Data engineer | It never disappears (REQ-175) |
| A stop of the run stood last on Research | Designer | It is the title and the first box |

### Not done

- **Entering data by a program is still not ready.** Missing: how products are made to fit (jobs = work for one unit × units), and a trial with real sources.
- Two rules without a formula (REQ-87, 99) and facts without limits (REQ-78) are marked *not in the first version*.
- The handle of the sheet lies below the first screen of a small laptop.
- The policy form shows values by tapping through them, and not as a list.
- A view of who owns the profits, a typical and a worst family, and a screen that answers "will AI do ...?" directly.
- The spec is long. It was not split.
- The table of new products was not run again with averages and ranges.

**The corrected rules, numbers and screens were not reviewed again.**

## Are these the right epics? Three reviewers

2027-01-02. Three AI reviewers were asked one question about the first list of ten epics. They are not people. All three said: right, with changes.

| Reviewer | Score |
|---|---|
| The goal and the user | 8 |
| Economics | 7 |
| Building and delivery | 8 |

| What they found | Who | What was done |
|---|---|---|
| Epic 7, AI as a change, is too big | 3 of 3 | Split: AI across many industries (7), and trade with AI from abroad (9) |
| **No epic repairs the history test, and until then jobs stay undetermined** for every change that saves 1% or more of all work a year | Economics | The repair is a part of epic 4. Settings chosen because they pass are judged by other facts |
| Firms that answer to pay could turn the jobs answer around and came too late | Economics | Tried in epic 4 |
| Checks with other rules, and with loops switched off, had no place | Economics | Epic 4, and epic 7 |
| Testing the guesses should come before help | The goal. *Economics and building would keep the order* | Moved before help, because a repair would change the results about help |
| New products should come before trade | The goal. *Economics and building would keep trade first* | Moved before trade |
| Real data should not come before loans, caution and pensions | Economics, and the goal for births and pensions | A new epic 10 |
| Nothing shows who gets stuck, or who receives the saving | The goal | REQ-231, 232 |
| Running many simulations, and installing the tool, belong to nobody | Building | REQ-233, 247 |
| The three words for a difference stood in epic 3 and were needed in epic 2; inequality was in no epic | Building | REQ-217 moved; REQ-234 |
| Epic 1 is really two | Building | Kept as one epic, built in two halves |

**Least sure, two of three:** the real economy. It may turn out to be two epics, one for filling in the numbers and one for comparing with past years.

The new list, and the requirements of epics 4 and 5, were not reviewed again.
