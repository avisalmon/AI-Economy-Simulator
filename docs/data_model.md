# Data model

> Status: **APPROVED by the owner on 2027-01-01.** Parts marked *proposed* or *provisional* are approved as a starting point and are checked while building.
> What the **user writes** is a model of its own: the [input model](input_model.md), a draft. It adds to this page, when it is approved: a *skill* with years to learn, a *population group* of each household, a *driver*, its use in each industry and its supplier abroad, and the *work for each person served* of a public service.
> Tested by hand in the [walkthrough](walkthrough.md). A later change to this document needs the owner's agreement.
> Revised on 2027-01-01 and 2027-01-02 with the owner's later decisions; they are listed in the decisions log of the spec.

## 1. Picture

The household first, then the whole economy.

```
Household  1 ──< 1..N  Person ──┬── Adult   N >── 1  Profession
(the shared wallet)             │           N >── 0..1  job (at a firm, the bank or the government)
     ▲                          └── Child   (no job, no wealth, costs money)
     │ child allowance, per child
Government
```

### The whole economy

```
                     wages, dividends
        ┌──────────────────────────────────────┐
        ▼                                      │
   Households ───────── spending ──────────> Firms
     ▲  │  ▲                                  │ ▲
     │  │  └── deposits, loans ──> Bank <─────┘ │  deposits, loans
     │  │                            ▲          │
     │  └─ taxes ─┐                  │ interest rate, reserves
     │            ▼                  │          │
     └──────── Government       Central bank    │
  benefits, public wages  └──── purchases ──────┘
```

Two things are shared by several classes:

| Shared part | Meaning | Who has it |
|---|---|---|
| Balance sheet | What it owns and what it owes | Household, Firm, Bank, Government, Central bank |
| Employer role | Has jobs, by profession, and pays wages | Firm, Bank, Government |

So the labour market treats every employer the same way, even though their money works differently.

## 2. Agents

Status words: **decided** (the owner said so), **proposed** (Claude's suggestion, not confirmed yet),
**provisional** (good enough to build with, to be checked while building).

### 2a. Units and rounding

| Quantity | Unit | Kept as |
|---|---|---|
| Time | one month | whole number |
| Work | one **beginner month**: what a beginner does in a full month. On the screen it can be shown as 160 hours | decimal |
| Work per unit in a recipe | beginner months per unit | decimal |
| Wage | money for one month of full work | decimal until paid |
| Goods, machines, materials | units | whole number of 1/1,000 unit |
| Money | money | whole number of 1/10,000 |
| Price | money per unit | decimal; an amount to pay = price × units, rounded once to the nearest 1/10,000 |
| Margin | share of cost. "Points" are added to it: 0.15 + 0.005 = 0.155 | decimal |
| Interest | share per year, divided by 12 | decimal |
| Homes, people, jobs | whole | whole number |

Value of a stock = its average cost. What is used or sold leaves at that average; the rounding difference goes with the last unit.

### Household: the shared wallet

One or more adults, and any number of children. Everything that is shared is here, and only here.

| Field | Type | Unit | Meaning | Status |
|---|---|---|---|---|
| members | list of Person | | Who belongs to it | decided |
| savings | stock | money | Cash that can be used at once | decided |
| assets | list | money | What it owns: home, rental home, shares, pension; see below | decided |
| loans | list | money, purpose, months left | What it owes, each loan by itself; `debt` is their sum | decided; list proposed |
| spending profile | attributes | | How much it tends to spend beyond its needs; see below | decided; form proposed |

Calculated, never stored: **household income**, defined once in the spec (REQ-20).
**Household needs** = the sum of the needs of its members, plus what is shared, such as housing.
**Net wealth** = savings + value of all assets − debt.

### Assets: what a household can own

The list of four is **decided**. The details are **proposed**. Cash in the bank is not here; it is already counted as savings.

| Asset | Brings in | Value moves with | How fast it becomes cash |
|---|---|---|---|
| Home it lives in | No money, but it saves rent | Home prices | Slow |
| Home it rents out | Rent, paid by another household | Home prices and rents | Slow |
| Shares in firms and the bank | Dividends | Profits | Quick |
| Pension | Nothing until retirement, then a regular payment | The shares and savings the pension fund holds | Locked until retirement |

- A rise in the value of an asset is not income. It becomes cash only when the asset is sold.
- The same change can hurt a household's wage and help its shares or pension.
- A household that owns no home pays rent, so rent is one of its needs.

### Pension fund

Follows from having pensions: somebody must hold them (**proposed**). It collects contributions from wages, invests them in shares and deposits, and pays
people who have retired. It owns nothing for itself: all it holds, it owes to households. This is how people who never bought a share still own part of the
firms.

### Person: an individual

| Field | Type | Unit | Who | Meaning | Status |
|---|---|---|---|---|---|
| household | link | | all | Exactly one | decided |
| parents | up to two links | | all | Kept after leaving home; used for inheritance and education | proposed |
| needs profile | link | | all | How much money this person needs; see below | proposed form |
| age | number | years | all | | decided |
| profession | link | | adult | Profession A, B, ... | decided |
| experience | years per profession | years | adult | In each profession the person has worked in; it is kept after moving | decided; kept per profession: proposed |
| skills | level for each skill | 0 to 1 | adult | What the person can do. Compared with what a profession requires | proposed |
| learning ability | number | 0 to 1, average 0.5 | all | How fast the person learns anything new; see below | asked for by the owner; form proposed |
| education | number | years | all | Learning completed so far; see below | asked for by the owner; form proposed |
| adaptability | calculated | 0 to 1 | adult | How able they are to change profession: from learning ability, education and age | proposed |
| job | link or none | | adult | None means not working | decided |
| wage | flow | money per period | adult with a job | Paid into the household's savings | decided |
| activity | one of | | adult | Working, looking for work, retraining, not looking, or in service | proposed |

**Unemployment is counted, never set:** the adults who are looking for work, divided by those who are working or looking. People in
retraining are not counted, and are always shown beside it (M20). Because a person who gives up also leaves this number, the share of adults **with** a job is shown too, and "ends well" uses it.

### Learning ability and education

Both are in the model at the owner's request. They are two different things, and the form is **proposed**.

| | Learning ability | Education |
|---|---|---|
| What it is | How fast a person learns | What a person has already learned |
| Where it comes from | Drawn at random when the person is created; does not change | Built up over years; costs time and money |
| What it does | Shortens retraining and raises its chance of success | Gives skills, and so opens professions |
| Can policy change it? | No | Yes |

```
age factor      = 1 - <AGE LOSS> * (age - <ADULT AGE>) / working life
adaptability    = learning ability * (1 + <EDUCATION BONUS> * education) * age factor        (kept between 0.1 and 1)
retraining time = <MONTHS PER SKILL> * missing skill / adaptability
```

```
education after one more month at school = education + min(1, schooling bought / normal amount) / 12      (M7 divides the cost)
skill at the start of working life   = the level a profession asks for * min(1, education / education it asks for)
```

We say *learning ability* and not *intelligence*, because that is the only thing the number does. It is not a measure of a person's worth, and by itself it does not
raise a wage: a wage comes from the work. It is an abstract number, not a test score.

**Three rules to keep us honest**

1. By default, learning ability is **independent** of family, wealth and profession. Any link is a setting that the user turns on, and is an `ASSUMPTION`.
2. Education depends on what the household and the government spend on a child (M7, M8). So money problems today can lower a child's education, and with it the professions
   open to them 15 years later. This is one more way for a change to spread: **from parents to children**. It needs time to pass for people (M1).
3. Every result that depends on these numbers is also run with everybody equal, to see what the difference really adds.

**Child:** a person with no profession, no job, no wage and no wealth. A child adds to the household's needs, and the household receives
a child allowance for it.

**A person never holds money.** Only the household does. This keeps one place for each amount, so nothing is counted twice.

### Needs profile: how much money a person needs

A general rule that the user defines, used for children and adults alike. Nothing about children is fixed in the model itself.

| Field | Type | Unit | Meaning | Status |
|---|---|---|---|---|
| name | text | | For example "child 1", "adult 1" | proposed |
| normal amount | list of (product, age from, age to, units) | units per month | How much is normally used, by product and age | proposed form |

How much of the normal amount **must** be bought depends on how necessary the product is; see the necessity scale under Product. That part is what this document calls
*needs*; the rest is *extras*. Because a need is a quantity, **its cost rises when its price rises**.

The simplest profile is one product with one amount for all ages. The general principle (a model of how much money it takes to support a child, for
education and the like) is **decided**; this form of it is proposed.

### Spending profile: how a household tends to spend

Needs are what people must have. Spending is what the household chooses on top of that. Two households with the same needs and income can spend
very differently. This is behaviour, and it is drawn at random for each household when the population is created (**decided**).

| Field | Type | Unit | Meaning | Status |
|---|---|---|---|---|
| tendency to spend | number | 0 to 1 | Of the income left after needs, the share that is spent. 0 saves everything, 1 spends everything | proposed form |
| use of savings | number | share per period, small | The share of existing savings that is spent each period | proposed |

```
surplus = income - needs - loans due
extras  = use_of_savings * savings + tendency * surplus      when the surplus is 0 or more
extras  = use_of_savings * savings + surplus                 when it is negative             (never below 0)
```

Loans are subtracted once, in the surplus. `savings` leaves out the dividends, rent and interest that arrived last month, because they are already in `income`.

**What is wanted is not always what can be paid.** First the household closes its gap (section 5, the list). Then it pays in this order, and stops when the money ends:

```
1. needs, rent included     what is missing is hardship, when it is more than 5% (REQ-25)
2. loans due                what is missing is a missed payment
3. extras
```

**Check by hand.** Income 20, needs 12, loans due 4, tendency 0.5, no savings: surplus 4, extras 2, and 2 is saved. Income 15 with savings 40 and `use of savings` 0.025: surplus −1, extras 1 − 1 = 0.

Income from assets counts one month after it arrives. Extras may grow above the normal amount when there is money. The tendency may fall as income rises (`<RICHER SAVE MORE>`): without it, moving
income from workers to owners would hardly change total spending.

**Why the second number exists.** Without it, a household that spends less than it earns piles up savings forever. That money never comes back to the
firms, so the economy could not stay stable. With it, savings settle at a level of their own: `(1 - tendency) * surplus / use_of_savings`.

**Illustration** with invented numbers: income 20, needs 12, starting with no savings, and for simplicity `use of savings` = 0.

| | Careful household (0.25) | Free-spending household (0.9) |
|---|---|---|
| Spends per period | 14 | 19.2 |
| Saves per period | 6 | 0.8 |
| Savings after 12 periods | 72 | 9.6 |
| One wage is lost, income 10: short by 2 | lasts 36 periods | lasts 4.8 periods |

Same work, same needs, same change, very different outcome.

The user defines the distribution (average and spread), not each household. The draw uses the run's seed, so a run can be repeated exactly. At first
it does not depend on income or profession; such a link can be added later.

### Caution: reacting before anything happens (optional)

A household may cut its spending because it is worried, before anyone loses a job. That this is in the model, and that it can be **used or not**, is
**decided**. The form is **proposed**.

| Field | Type | Meaning |
|---|---|---|
| caution | number, 0 or more, drawn at random per household | How strongly it cuts spending when worried. 0 means it does not react |
| worry | calculated each month, 0 to 1 | The shortfall the household expects over `<WORRY HORIZON>` months that its savings cannot cover, as a share of its needs over those months |

```
worry             = max(0, expected(needs not covered by income) * horizon - savings) / (needs * horizon)
spending on top of needs = (the amount from the spending profile) * max(0, 1 - caution * worry)
```

Worry looks only at danger to the **needs**. So a rich couple hardly reacts to the loss of one wage, and that is a limit of this rule. Needs themselves are never cut by worry. **With the option off, or caution 0, the result is exactly the spending profile above**; this is a test.

Why the expected shortfall, and not simply the chance of losing a job: it gives the right order for couples. Invented numbers, for a couple with no savings: each partner earns 10, needs
are 16, and each has a 10% chance of losing work. If the risks are independent the worry is 7.75%. If they always fall together it is 10%. With caution 5,
the first couple cuts its extra spending by 39% and the second by 50%.

### Matching table: who lives with whom

Used when the population is created, to place adults into households, and later for new adults (REQ-16). That there must be statistics for who is matched with whom is
**decided**; the form below is **proposed**.

| Field | Type | Meaning |
|---|---|---|
| single share | 0 to 1, per profession | How many adults of this profession live without a partner |
| pair share (A, B) | 0 to 1 | Of all couples, the share made of one adult from A and one from B |

The table must agree with the number of people in each profession: every couple of A with B uses up one person from each. The simulator refuses a
table that does not add up.

**Shortcut, one number instead of a table:** *sorting* `s`, from 0 to 1. At 0 partners are matched at random. At 1 everyone is with someone from their
own profession. In between, with `p(A)` the share of profession A among people in couples:

```
pair(A, A) = (1 - s) * p(A)^2        + s * p(A)
pair(A, B) = (1 - s) * 2 * p(A)*p(B)                for A different from B
```

This always agrees with the number of people in each profession. Example: 20% of partnered people are in A. With `s = 0`, 20% of them have a partner
who is also in A. With `s = 0.5` it is 60%.

Later the table can depend on more than the profession, for example income or experience.

### Family statistics: how many children

The user gives shares, as for the professions (**decided**: families differ, and the population stays steady; the form is *proposed*). Invented example:

| Children in a family, over its whole life | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Couples, as the user gave it (average 2.0) | 10% | 20% | 40% | 20% | 10% |
| Couples, as the model uses it when 20% of the adults live alone (average 2.4) | 5% | 14% | 38% | 26% | 18% |
| People living alone | 80% | 15% | 5% | 0% | 0% |

**Why the model moves the shares.** Every adult must be replaced by one child, otherwise the number of workers changes over the years, and we would take that for an effect of the change. People who live alone have few children, so couples need more. Both lines are shown to the user (spec, REQ-17).

In a small test over 40 years the number of workers, retired people and children stayed the same. The families really had somewhat fewer children by the age of 46 than they wanted, so the shares that came out are always shown too.

**When people die** has one number, the average years after work. Nobody dies before retirement (**decided**); a change can still remove people of any age.

### Profession

Abstract: A, B, C. The model never knows what it stands for. Fields are **proposed**.

| Field | Type | Meaning |
|---|---|---|
| name | text | Only a label |
| skills required | list of (skill, level 0 to 1) | What the work demands. Skills are abstract too: skill 1, skill 2 |
| going wage | money per month | What a beginner in this work is paid; moves with shortage and surplus. The user gives the first one, also for a future profession |
| education asked for | years | Below it, the missing part must be learned first |

**Experience is one straight scale, and people are spread evenly along it (decided).** Somebody at the end of working life costs twice as much as a beginner and is worth twice as much, and everything
between is linear. In every profession, experience at the start is spread evenly from 0 to a full working life. This is done through age: the ages of adults are spread evenly, and experience is the years since they became adults.

```
level = 1 + min(1, experience in this profession / working life)        from 1 (beginner) to 2 (senior)
wage  = going wage * level
work done in an hour = level
```

Example with a working life of 40 years and a going wage of 10:

| Experience | Level | Wage | Work done | Cost of one unit of work |
|---|---|---|---|---|
| 0 years | 1 | 10 | 1 | 10 |
| 20 years | 1.5 | 15 | 1.5 | 10 |
| 40 years | 2 | 20 | 2 | 10 |

What follows from it:

- **The average level in every profession starts at 1.5.** In calm times it stays near it, a little lower because nobody gains experience while out of work: some retire at the top and the same number begin at the bottom. After many people change profession it is
  lower for a time, and that is a real effect of the change.
- **The firm does not care who does the work,** because a unit of work costs the same from everybody. So people are dismissed and hired **at random**, without regard to experience.
- **The household does care.** Who moves to a distant profession starts again at level 1 and loses up to half of the wage. In a close one, part of
  the experience counts (proposed): `years kept = years * (1 - missing skill / sum of all levels the new profession asks for)`. So an engineer who moves to another kind of engineering loses little.
- **The model does not deal with junior and senior workers as a separate problem.** This is the owner's decision; see section 9.

How much a profession is needed is not stored here. It comes from the firms, because each product needs a different mix of professions.

### Movement table: changing profession

People cannot simply be moved to where the work is. Changing profession has a **cost in time and in money**, and it depends on both where the person comes
from and where they are going. So it is a two-dimensional table, from profession to profession (**decided**).

| For each pair (from, to) | Unit | Meaning | Status |
|---|---|---|---|
| time | periods | How long retraining takes; no work in the new profession until it ends | decided |
| money | money | What it costs | decided |
| chance of success | 0 to 1 | How likely it is to work | proposed |

The table is **not symmetric**: A to B can be easy while B to A is hard. Some moves can be impossible. The person then scales the numbers: age and
adaptability make the same move easier or harder (**proposed** form).

**Filling the table without typing every pair (proposed).** Ten professions have 90 moves. The table can instead be calculated from the skills: a move costs
according to the skills that are **missing**, and skills the person already has cost nothing. Any pair can still be set by hand.

Illustration with invented levels, using real names only to make the story clear:

| | Technical skill | Medical skill |
|---|---|---|
| Engineering profession 1 | 0.8 | 0 |
| Engineering profession 2 | 0.9 | 0 |
| Medical profession | 0.3 | 0.9 |

Missing skill from engineering 1 to engineering 2: 0.1, easy. To medicine: 0.9, very hard. From medicine to engineering 1: 0.5, in between.
The direction matters, and nobody had to state it.

**What this produces.** Open jobs and unemployed people can exist side by side, because the people cannot do those jobs yet. That is how long unemployment
appears in the model, without being a setting.

### New professions that nobody knows yet

The model does not need to know what they are. We assume some number of new professions, with abstract names and abstract moving costs, exactly like
the existing ones (**decided**). No new mechanism is needed.

Such a profession can also be an old one with **updated skills**, and it can come with a new product: see [New products, and policies](extensions.md).

How it works (**proposed**): a future profession is in the list from the beginning, with its skills and its row and column in the movement table, but no
product needs it, so nobody works in it. A change makes it needed: from some moment, a product requires work of this profession. Then jobs open, and
people start moving towards it.

Two consequences:

- **At first nobody has the profession.** Everyone who enters comes through the movement table. How close the new profession is to the old ones decides who
  can enter, and how fast.
- **It is an assumption, not a result.** How many new professions appear, when, and how hard they are to enter are chosen by the user. Each result that
  depends on them must say so, and be compared with a run that has none.

### Product

What a firm makes and others buy. It connects people's spending to people's jobs. Abstract: product X, product Y. (The owner accepted this description; the
exact fields are **proposed**.)

**What it takes to make one unit** (a *recipe*; a product can have more than one)

| Field | Unit | Meaning |
|---|---|---|
| work | beginner months of each profession per unit | The mix of professions. A senior does two in one month |
| materials | units of other products per unit | What is bought from other firms |
| machines | capital per unit | The equipment needed. Machines are a product like any other, and so is an AI service: made by a firm or bought from outside, so the money always has a receiver |

**A new technology is a new recipe (proposed).** A change makes it available. Then, as the user chooses:

| Mode | What happens |
|---|---|
| Automatic | The firm moves to the new recipe along the curve the user gave |
| The firm decides | It moves step by step while the new recipe is cheaper at today's wages and prices, and the cost of switching is earned back within `<PAYBACK MONTHS>` |

Output is the sum of both recipes, so the old one goes on until there are enough people for the new one. Otherwise a new profession that nobody has yet would stop all production.

**How people want it**

| Field | Unit | Meaning |
|---|---|---|
| normal amount | units per month | Listed in the needs profiles; per product, so no separate categories are needed. A new product has none: it takes a share of the extras (spec, REQ-114) |
| **necessity** | 0 to 1 | Where it stands between a luxury (0) and a necessity (1); see below |
| reaction to price | number | How much demand falls when the price rises. Economists call it price elasticity |

**The necessity scale**

Products stand on a scale from necessity to luxury: bread is not like wine or a vacation (**decided**). The rule below is **proposed**. One number per product, from
0 to 1, divides the normal amount in two:

```
must be bought = necessity * normal amount           (the need)
may be bought  = (1 - necessity) * normal amount     (the extra; grows or shrinks with the money that is left)
```

Real names are used here only to make it clear. A household normally spends 20:

| | Necessity | Normal: 20 | Money falls to 16 | Money falls to 12 |
|---|---|---|---|---|
| Bread | 0.9 | 10 | 9.5 (−5%) | 9 (−10%) |
| Clothes | 0.5 | 6 | 4.5 (−25%) | 3 (−50%) |
| Vacation | 0 | 4 | 2 (−50%) | 0 (−100%) |

So the reaction to income does not have to be set separately; it follows from the necessity. Below 12 in this example the needs themselves are not covered: that is
hardship, and the least necessary needs are cut first.

What follows from the scale:

- **A change travels to luxury first.** When people lose income, or only worry, the firms that make luxuries lose sales first, and their workers are hit next,
  even if the change had nothing to do with them.
- **A price rise in a necessity hurts the poor most.** If bread becomes 20% more expensive, the needs above cost 13.8 instead of 12. A household with 12 is short by 15% of
  its money. A household with 40 pays the same 1.8 more, 4.5% of its money, and only gives up some extras.
- **How safe a profession is depends also on what it makes,** not only on technology.

Every product in a needs profile must be made by some firm or offered from outside. Rent is a product too: the use of a home, sold by its owner.

A technology change enters through the first table: less work of some profession per unit. A change in taste enters through the second; necessity itself can also
be changed, for example when something that was a luxury becomes something nobody can do without.

### Firm: one firm stands for a whole industry

**Decided by the owner:** each firm represents everyone who makes that product. So there is one firm per product, and a buyer never has to choose between two sellers.
What is lost: winners and losers **inside** an industry. What is kept in other ways:

| In the real world | In the model |
|---|---|
| Firms compete | A number per product, *competition*, from 0 to 1: how much of a new recipe's saving reaches the price (spec, REQ-42) |
| A new firm opens | The industry adds capacity and jobs (REQ-43), or a new product starts, with a firm of its own (REQ-114) |
| One firm closes | The industry shrinks: part of its machines, jobs and debts go (section 7) |


Makes a product and sells it. It must be modelled completely, with its own assets and members, to have the full picture (**decided**). The fields are
**proposed**.

| Field | Type | Unit | Meaning |
|---|---|---|---|
| product | link | | What it makes |
| workers | list of jobs | | Its members, each in a profession and level |
| cash | stock | money | Kept as a deposit in the bank |
| goods in stock | stock | units and value | Made and not yet sold |
| machines | stock | units; the value is kept beside it | Wear out, and are renewed by investment. Production depends on the units, so a change in their price does not change what can be made |
| materials in hand | stock | units and cost | Bought last month, used this month |
| loans | stock | money | What it owes the bank |
| owners | shares per household | | Who receives the profit. Without owners the profit has nowhere to go |
| price | number | money per unit | What it charges |
| margin | number | share of cost | The profit on each unit. **A result:** it moves, and may settle at a new level (owner's decision). A shortage adds a temporary part (REQ-47) |
| competition | number | 0 to 1 | What share of the saving from a new recipe reaches the price at once. The rest goes into the margin. Wages and materials reach it in full |
| barrier | number | share of cost | How high the margin can rise before it attracts new capacity that presses it down |
| expected demand | number | units per period | What it thinks it will sell |

Each period it estimates demand, hires or dismisses, produces, sets its price, pays wages, and pays part of its profit to the owners as dividends.
Firms create the demand for work. New capacity and new products create new demand for work (**decided**; M16).

### Bank: a special kind of firm

Like a firm it has workers, owners and profit. Two things are different: what it sells is credit, and **its balance sheet is reversed**: people's savings are
what the bank owes, and people's loans are what the bank owns. (**Proposed**.)

| Field | Type | Unit | Meaning |
|---|---|---|---|
| all that a firm has, except goods in stock | | | |
| deposits | stock | money | Owed to households and firms |
| loans given | stock | money | Owed by households and firms |
| interest on loans, on deposits | numbers | per period | The difference is its income |
| lending limit | rule | | How much it may lend compared with its own capital |

The bank has no cash of its own in a bank: it pays by writing a deposit. **Its own capital** = loans + government debt + reserves + real things − deposits − what it owes the central bank. Its
shares are not counted, or a rise in their price could stop it from lending.

**Profit of the bank** = interest received − interest paid − wages − wear − loans lost. Its capital above `<BANK MINIMUM>` + `<BANK TARGET>` of its loans is paid to the owners, so money is not trapped there either.

**Settlement is automatic.** Tax, for example, has four sides: the household's deposit falls, what the bank owes falls, the bank's reserves fall, and the government's account rises. When the bank is short of
reserves, the central bank lends them at the basic rate, without limit in stage 1.

When borrowers cannot repay, the bank loses capital and can lend less. In this way a change can spread to people who have nothing to do with it.

### Government: its own class, also an employer

It employs people and pays wages like a firm, but it does not sell. Its income is taxes, and it may spend more than it collects. (**Proposed**,
except the child allowance, which is **decided**.)

| Field | Type | Unit | Meaning |
|---|---|---|---|
| workers | list of jobs | | For example teaching or health work, as abstract professions |
| tax rules | four rates | | On wages, profits, purchases, and income from assets (M6) |
| welfare rules | list of rules | | Who receives money, and how much; see below |
| debt | stock | money | What it has borrowed to cover a deficit |
| debt goal | number | money | Above it taxes rise, below it they fall. Fixed (REQ-54) |

### Public service: army, hospital, school

Works like a firm in most ways: it has workers in professions, buys products from firms, and produces something. The difference is **who pays**: a firm lives on
sales, a public service lives on money from the government. So both are the same kind of organisation with a different source of income (**proposed**).

| Example | Produces | Paid by |
|---|---|---|
| Private hospitals | Health care, a product people need | Sales: it is simply a firm |
| Public hospital | The same product | Government, and perhaps a small payment by the household |
| Army | Security, which nobody buys one unit at a time | Government only |

Nothing in the model is called "army" or "hospital"; these are public services with different numbers.

**Compulsory service (optional, proposed):** some young adults leave the labour market for a number of periods at low pay, and then return. It needs one more value
for a person's activity: *in service*.

### Welfare rule: giving money to people

A decision of the government to give money, written as a general rule. Each period the government checks every rule for every household and pays into the
household's wallet. (Discussed with the owner; the form is **proposed**.)

| Field | Meaning | Unemployment benefit | Child allowance | Income support |
|---|---|---|---|---|
| condition | Who is entitled | An adult is looking for work | A child in the household | Income is below a line |
| amount | How much | Share of the last wage | Fixed per child | What is missing up to the line |
| duration | For how long | Limited number of periods | Until an age | As long as it is true |

The three columns are examples of the same rule, not three mechanisms. A payment to everybody is the same rule with no condition.

The money comes from taxes or from borrowing. So a change that costs jobs hits the government twice: it collects less and pays more.

### Outside world (optional)

All other countries, as one element. It can be switched off, and then the economy is closed. (The owner asked how to model it; the form is **proposed**.)

| Field | Unit | Meaning |
|---|---|---|
| demand for our products | units per period, per product | Exports: money comes in |
| products it offers | price, per product | Imports: money goes out. Set from outside, not by the model |
| ownership | shares | Which part of our firms it owns; that part of the profit goes abroad |
| balance | money | What it has accumulated from us, or owes us |
| exchange rate | number | 1 at the start. It moves slowly against the gap between imports and exports, and against what we owe abroad (spec, REQ-57) |

If a firm replaces a local worker with a service bought abroad, the wage stops and the payment leaves. The money does not disappear: the outside world now
holds a claim on our economy. It comes back as purchases of our exports, when the exchange rate has made them cheap enough.

### Change

What the user introduces into a stable economy. The word is *change*, not shock; a shock is a sudden change (**decided**). The fields are **proposed**.

| Field | Meaning | Example: technology | Example: disaster |
|---|---|---|---|
| what | The number in the model that changes | Work of profession A per unit of product X | Machines |
| for whom | All, an industry or a profession | Industry X | Industry X |
| how much | To a new value, or by a share | Down by 40% | Down by 25% |
| start | When it begins | Period 24 | Period 24 |
| speed | From sudden to slow; how many periods until it is complete | 60 periods | Sudden |
| lasting | Permanent, or returns after some periods | Permanent | Permanent; firms must rebuild |

- **A change may only touch a cause.** Causes: recipes, normal amounts and necessity (what people want), how much households spend (a factor on extras, or on all spending), purchases and jobs of the government, exports at the start, machines or people that disappear, tax rates, welfare rules, moving costs, prices abroad, births, competition, a new product (spec, REQ-114), the conditions of retraining, and money given by the government, once or every month (policies: REQ-115 to 117).
  Results such as unemployment, total income or inequality can never be changed directly.
- **Several changes can run together**, for example a technology that removes work from profession A and creates the need for a new profession.
- **The reason is only a label.** The model does not read it.
- **A change of size zero gives exactly the run without a change.** This is a test.

### Central bank: a policy rule

Not a firm and not an ordinary bank: it does not seek profit and does not serve households. It sets the interest rate by a rule, for example
raising it when prices climb. (**Proposed.**)

| Field | Type | Meaning |
|---|---|---|
| interest rate | number | The base for the bank's own rates |
| rule | rule | How the rate reacts to prices and unemployment. Can be switched off for a fixed rate |
| reserves | stock | Money the bank holds at the central bank |

**Who creates money.** Both do. The central bank creates reserves. An ordinary bank creates a deposit whenever it gives a loan, and the deposit disappears
when the loan is repaid. This does not break the accounting rule: the new deposit and the new debt are equal, so nobody becomes richer by it. In the real
economy most money is created this way ([Bank of England, 2014](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy)).

## 3. Relationships, in words

- Each person follows one needs profile. One profile serves many people.
- A household has one or more people. A person belongs to exactly one household.
- An adult has one profession. A profession has many adults.
- An adult has one job or none. The wage belongs to the job; the money goes to the household.
- The government pays each household an allowance for each of its children.
- A firm, the bank and the government each have many jobs. A job belongs to one employer and is held by one adult.
- A profession requires skills. Between every two professions there is a move, in each direction, with its own time and cost.
- A product needs work from many professions, and may need other products. This is what gives professions work.
- A firm makes one product. A household can own shares in many firms, and a firm can have many owners.
- Households and firms keep their money in the bank, and may owe it money.
- The central bank sets the rate from which the bank sets its own rates.

### Why it is built this way: one change, three outcomes

Illustration with invented numbers, before any benefits. In both families each adult earns 10 per period, the family spends 16, and has saved 24.

| What happens | Income | Short by | Savings last |
|---|---|---|---|
| Nobody loses a job | 20 | nothing; saves 4 | grows |
| One partner loses a job | 10 | 6 per period | 4 periods |
| Both lose their jobs | 0 | 16 per period | 1.5 periods |

Losing twice the income makes the savings run out almost three times faster. It follows that **how professions are spread inside households matters**:
two partners in profession A are hit together, while partners in A and B protect each other. A model of separate individuals cannot show this.

### How a mixed household behaves

That two professions in one home change how the household behaves is **decided**. The rules below are **proposed**.

1. **There is no special rule for each pair of professions.** The household looks at its own situation: total income, needs, savings, debts, and how
   likely each adult is to lose work. Different pairs then behave differently by themselves. With a rule per pair, 10 professions would need 55 rules.
2. **"Sensitive" is not an attribute of a profession.** It depends on the change. A profession that is safe from one change may be the first to be hit by
   another. Each household therefore has an *expected risk* for each adult, which moves over time.
3. **What matters is the risk of being hit together.** Invented numbers: each adult has a 10% chance of losing work. If the two risks are independent, the
   chance that both lose is 1%. If they always fall together, it is 10%. The average expected income is the same, but the danger of having no income at all is
   ten times larger.
4. **What can follow from it:** a household at higher risk saves more and spends less, borrows less, and holds less in assets that are hard to sell. A
   household with one safe wage can afford to let the other adult retrain, or wait for a better job.

Rule 4 means a change can affect the economy **before** anyone loses a job: if many households become worried and spend less, firms sell less.

## 4. Who owns and who owes

**Proposed.** `+` is owned, `−` is owed. Every financial row adds up to zero, because every debt is somebody's asset.

| | Households | Firms | Bank | Pension fund | Government | Central bank | Outside world | Sum |
|---|---|---|---|---|---|---|---|---|
| Deposits | + | + | − | + | | | + | 0 |
| Loans | − | − | + | | | | | 0 |
| Government debt | | | + | | − | + | | 0 |
| Government's account | | | | | + | − | | 0 |
| Reserves | | | + | | | − | | 0 |
| Central bank's loans to the bank | | | − | | | + | | 0 |
| Shares in firms and the bank | + | − | − | + | + | | + | 0 |
| Pension rights | + | | | − | | | | 0 |
| Goods in stock, and materials in hand | | + | | | | | | real |
| Capital (machines, buildings) | | + | + | | + | | | real |
| Homes | + | | + | | + | | | real |
| **Net worth** | + | ± | ± | 0 | + or − | 0 | + or − | = all real things |

Net worth is what is left of each column. Firms, the bank and the pension fund belong to somebody, so at the market value of shares their own line shows only the difference between that value and what they really hold. The central bank passes all its profit on, so its line is 0.

The bank holds a home only after taking it for an unpaid loan, and the government holds homes or shares only from people who died without heirs or after rescuing the bank; both sell them.

Public services belong to the government's column. The outside world's balance is shown here as a deposit; if we export more than we import for long enough it
becomes negative, meaning that the outside world owes us.

Real things have no one who owes them, so they do not add up to zero. They are the true wealth of the economy.

## 5. How money moves in one period

**Proposed.** `+` receives, `−` pays, `− +` both, each time between two different members. Every row adds up to zero, and so does every month of a run. A row that is not here cannot happen: the ledger refuses it.

**Income and spending**

| Flow | Households | Firms | Bank | Pension fund | Government | Central bank | Outside world | Sum |
|---|---|---|---|---|---|---|---|---|
| Wages | + | − | − |  | − |  |  | 0 |
| Transfers to households: benefits, allowances, income support, a one-time gift | + |  |  |  | − |  |  | 0 |
| Purchases by households (purchase tax is a separate row) | − | + |  |  |  |  |  | 0 |
| Purchases by the government |  | + |  |  | − |  |  | 0 |
| Materials bought by firms |  | − + |  |  |  |  |  | 0 |
| Machines |  | − + | − |  | − |  |  | 0 |
| New homes and repairs | − | + | − |  | − |  |  | 0 |
| Training | − | − + |  |  | − + |  |  | 0 |
| Fees for public services | − |  |  |  | + |  |  | 0 |
| Rent | − + |  | + |  | + |  |  | 0 |
| Exports |  | + |  |  |  |  | − | 0 |
| Imports | − | − |  |  | − |  | + | 0 |
| Tax on wages | − |  |  |  | + |  |  | 0 |
| Tax on profits |  | − | − |  | + |  |  | 0 |
| Tax on purchases | − |  |  |  | + |  |  | 0 |
| Tax on income from assets | − |  |  |  | + |  |  | 0 |
| Pension contributions | − |  |  | + |  |  |  | 0 |
| Pensions | + |  |  | − |  |  |  | 0 |
| Pension account inherited | + |  |  | − |  |  |  | 0 |
| Between households: a gift to a child who leaves, an inheritance, two wallets that become one | − + |  |  |  |  |  |  | 0 |
| Estate without heirs | − |  |  |  | + |  |  | 0 |
| Dividends | + | − | − + | + | + |  | + | 0 |
| Interest on loans | − | − | + |  |  |  |  | 0 |
| Interest on deposits | + | + | − | + |  |  | + | 0 |
| Interest on government debt |  |  | + |  | − | + |  | 0 |
| Interest on reserves |  |  | + |  |  | − |  | 0 |
| Interest on central bank loans |  |  | − |  |  | + |  | 0 |
| Central bank profit, or its loss with the opposite sign |  |  |  |  | + | − |  | 0 |

**Borrowing, lending and buying what already exists.** These are not income; they move between rows of section 4.

| Flow | Households | Firms | Bank | Pension fund | Government | Central bank | Outside world | Sum |
|---|---|---|---|---|---|---|---|---|
| New loans and repayments | + − | + − | + − |  |  |  |  | 0 |
| Government debt sold or repaid |  |  | + − |  | + − | + − |  | 0 |
| Central bank loans to the bank |  |  | + − |  |  | + − |  | 0 |
| New shares, for new machines or for a new firm | − | + |  | − |  |  | − | 0 |
| Trade in existing shares | + − |  | + − | + − | + − |  | + − | 0 |
| Trade in existing homes | + − |  | + − |  | + − |  |  | 0 |
| Rescue of the bank |  |  | + |  | − |  |  | 0 |

For every column: what came in − what went out, in both tables together = the change in its deposit (for the bank: in its reserves less deposits; for the government: in its account). This is the budget of each sector, and it is checked every month.

**Changes that are not payments** also need two sides, and the ledger records them in the same way:

| Change | What moves |
|---|---|
| A new loan | The bank gains a loan and owes a new deposit; the borrower the opposite |
| A loan that will not be repaid | The loan disappears; the bank's capital falls and the borrower's wealth rises by the same amount |
| The bank takes a home | The home moves to the bank at its price, and the loan falls by that amount. What the home is worth above the loan is paid to the household; what is missing is a loan that will not be repaid |
| Destruction | Counted by itself, apart from profit, saving and wear |
| A change in the value of shares | The owner's wealth changes, and the other side is the same amount in the "shares" row of the firm |
| A change in the value of pension rights | Equal to the change in what the fund holds |
| A change in the value of homes, machines, materials or stock | Only the owner's wealth changes. Goods, machines and materials stay at average cost, so they change only when used, worn or destroyed |
| Death | Everything moves to the heirs; debts are paid first, and what is missing is a loss for the bank |
| Making, using, wearing out, destruction | Goods, materials, machines and homes appear and disappear, counted in units. Their value moves against an account of gains and losses of the owner |

**Cost of what was made** = all wages paid this month, also to people who had too little to do, + materials used + wear. **Profit of a firm** = sales + change in stock at cost + interest on its deposits − wages − materials − training it pays − wear of machines − interest on loans. What was destroyed is taken from the owners' wealth, not from profit. When the profit is negative there is no tax, and the loss lowers the tax of later months. Repaying a loan is not a cost.

### When income does not cover needs

**Provisional.** The owner: it looks right, but we are not sure, and will find out while building. So the order is a **setting of the run**, a list that can be
rearranged, and not something fixed in the model. What is not provisional: every step must balance, so each one names the other side.

| Order | The household | The other side |
|---|---|---|
| 1 | Cuts extras, as in the formula of its spending profile | Firms sell less |
| 2 | Uses savings | The bank owes it less |
| 3 | Sells shares | Somebody must buy them, and at what price |
| 4 | Borrows | The bank must agree; it gains a claim |
| 5 | Sells a home: a rental first, its own last | Somebody must buy it; afterwards the household pays rent |
| 6 | Cuts needs: counted as real hardship | Firms sell less |

**When.** In step 7 of the month, when the income of the month is known and before anything is bought. Each line is one round over all households that are still short; the money arrives at once. So the lines can be
rearranged, and nobody goes without food while owning something that could be sold.

The pension stays locked. A household that cannot repay a loan makes a loss for the bank.

**Selling needs a buyer.** If many households must sell in the same month, prices fall, and everyone who owns the same asset becomes poorer, including those
whom the change did not touch. This is one more way for a change to spread.

### Two checks that the model must pass

**Decided.** They are different, and passing one says nothing about the other.

| | Balance | Stability |
|---|---|---|
| Question | Does money appear or disappear? | With no change, does the economy settle and stay there? |
| How strict | Exact, every period, for every run. A run that fails stops | Within limits that the spec will set |
| Fails when | A payment has no receiver, or a debt has no owner | Prices, unemployment or savings run away, or the economy shrinks to nothing |

**Balance in four rules (proposed form):**

1. Every entry has two or more sides that add up to zero. A payment leaves one wallet and enters another.
2. Every financial row in section 4 adds up to zero.
3. Each stock at the end = the stock at the start + what came in − what went out + change in value.
4. **Things balance too, not only money.** A firm cannot sell more than it has made, and nobody works more than full time. This was added after the
   [walkthrough](walkthrough.md), where the money balanced while the firm sold goods that did not exist.

**What stability needs (proposed form).** When somebody spends less than they earn, somebody else must spend more than they earn; otherwise firms cannot sell
what they make, and the economy shrinks. Written for the whole economy:

```
saving of households, firms, bank and pension fund
      = their investment + (all the government pays out - all it receives) + (all the outside world pays us - all we pay it)
```

The two brackets are the income and spending table above: the whole government column and the whole outside column. Saving and investment are both taken before wear. Investment includes changes in stock and new homes. Changes in value, lost loans, inheritance and rescues are outside this line and are listed apart. This always holds as accounting. The question for stability is whether it holds at a level where people have work, and whether the economy returns
there after a small push.

**What gives the economy a resting point (proposed, and tested in miniature).** The first rules had none: with no change at all, wages and prices went down forever. What is needed:

1. **Normal movement.** People leave jobs and find new ones every month, also in calm times.
2. **A level to compare with, and patience.** Wages move slowly when smooth tightness (open jobs / (open jobs + people looking)) differs from what people are used to, and the margin when stock differs from the wanted stock.
3. **Firms that expect empty places.** They advertise more jobs than they need to fill. Otherwise they are always short of goods, and the margin climbs by itself.
4. **Slow buying of machines.** A firm closes about 2% of the gap each month. Slower, and it cannot follow an economy that grows; at 4% and above, a small rise in sales brought a flood of orders for machines, which raised sales again, and the test went into long swings.
5. **No trapped money** in firms or in the bank.
6. **One anchor for prices.** The government's debt goal. It is a fixed amount of money. It stops prices from sliding forever, but does not bring them back to the old level. Bringing them back would be an initiative of the government, and that is off (spec, section 0).

**What may stay different forever after a permanent change (decided by the owner):**

| | May settle at a new level? | How |
|---|---|---|
| Unemployment | Yes | What people are "used to" slowly follows what really happens, with `<HOLD>` 0 |
| The split between wages and profit | Yes | The margin has no normal value to return to; only new capacity above a barrier presses it down |
| The general level of prices | Yes, once; then it stops | The fixed debt goal holds the amount of money. Without it prices would move without end |

These rules were tested in a throwaway model (two industries, two professions, retraining, machines, loans and a bank, one average household, a government that does not react, invented numbers; not in the repo). **Not in the test:** single people and families, luck,
pensions, homes, ageing, new products, new professions. **The test is older than the later corrections:** the price of a shortage that fades (REQ-47) and the payout of a firm that misses machines (REQ-44). It was not repeated, so its line about the earthquake was taken out. It also used the older rule for pay, and only the choices of *spending lags* (spec, REQ-130). Newer tests, with single people: [the core example](core.md) and [new products](extensions.md).

300 random settings. In 21 the chosen quit rate and starting unemployment did not fit, and the start was refused, as it should be. In the other 279, with `<HOLD>` 0:

| Change | Settles | Unemployment after 10 years, middle case (and 8 of 10 cases) | Prices after 10 years | Unemployment at the end |
|---|---|---|---|---|
| Households spend 10% less for 3 months | 279 | 0.0 (−0.2 to +0.1) | 0% | 0.0 |
| Industry X needs 40% less work of profession A, over 60 months | 279 | +8.0 points (+5.9 to +11.0) | −17% | +6.9 |
| Both industries need 20% less work | 279 | +9.7 (+7.3 to +14.1) | −24% | +9.3 |
| Both need 15% more work | 248 | −3.2 (−5.2 to −1.6) | +53% | −3.2 |
| Taste moves from X to Y | 279 | +0.1 (−0.1 to +0.6) | +2% | 0.0 |

"The end" is about 80 years later. 264 of the 279 were back within 10 years after the small push.

| The same with | Settles after 20% less work | Unemployment at the end | Prices at the end |
|---|---|---|---|
| `<HOLD>` 0 (the normal run) | 279 | +9.3 points | −28% |
| `<HOLD>` 0.5 | 122 | +0.7 | −62% |
| `<HOLD>` 0, and wages three times faster | 277 | +6.3 | −45% |

**What this says, and what it does not**

- The direction comes from the change: less work needed raises unemployment, more work needed lowers it.
- **After work is saved, unemployment ended higher in every one of the 279 settings.** So in this small model it is not an open question, and we must say so. What could bring jobs back was missing from the test: new products, new professions, and firms that use more people when they are cheap. **The big review showed that this explanation was wrong, or at least not the whole reason:** three quiet choices decide it (spec, REQ-130).
- `<HOLD>` decides whether it lasts. 0 is a choice, made because the owner allows a new level; it is not a finding.
- When work disappears slowly, almost nobody is dismissed: firms do not replace those who leave. So the loss falls on people who are looking, and later on new adults.
- After an earthquake, a firm ran out of cash in 28 settings, because the bank could not lend more. There REQ-45 and REQ-46 decide, and they were not in the test.
- An earlier version, with one industry, gave different numbers (prices −60%). So the sizes depend on the design, and only directions and comparisons may be trusted.

All this shows that the rules **can** be stable. It does not show that the full model is, nor that the real economy behaves so.

### 5a. Calculating the start

**Proposed.** The user gives: people in each profession, `<START UNEMPLOYMENT>`, first going wages, first margins, recipes, normal amounts and necessity, what the government buys and employs, tax rates, and who owns what. The program
finds everything else, so that nothing moves:

| # | Calculates | How |
|---|---|---|
| 1 | Work available | In each profession: people × (1 − starting unemployment), less the jobs of the government and the bank, × average level |
| 2 | Costs and prices | For all products together: `price = (1 + margin) * (work * wage + materials * their prices + wear * price of machines)`. Linear equations, solved exactly |
| 3 | Incomes and spending | REQ-20, 21 and 24 for the average household of each kind, with savings of step 6 |
| 4 | Quantities | Each product = households + government + materials + worn machines + exports |
| 5 | Mix of the recipes | For each profession, its work per unit in all recipes is multiplied by one number, so that the work needed of each profession equals the work available. **Only the mix can be found this way:** if all recipes were 20% smaller, people would simply buy more, and the same people would work. So the numbers are chosen so that their average, weighted by work, is 1, and the size stays as the user gave it |
| 6 | Stocks | Savings = `(1 - tendency) * surplus / use of savings`, never below 0; the wallet also holds last month's income from assets. Cash of firms so that what is paid out equals the profit: `<CASH BUFFER>` × monthly costs + `(1 - <PAYOUT>) / 0.1 - 1` times the profit after tax. Machines and stock at their wanted levels. Loans of firms at `<LOAN SHARE>`. Bank capital at its target, and the bank pays out all its profit. Then **government debt = deposits + bank capital + the government's account − loans − machines and homes of the bank**; the goal is set to it |
| 7 | Taxes | All the user's rates are multiplied by one number, so that the government receives what it pays out. The result is the *starting rate* of REQ-54 |
| 8 | Open jobs | `leavers = <QUIT RATE> * people with a job + people who retire`. `Looking` = people without a job at the moment of applying, so this month's leavers and new adults are in it. Find the number of advertised jobs `V` for which `V * (1 - exp(-<MATCH CHANCE> * looking / V)) = leavers`. Starting tightness = V / (V + looking), and `usual` starts there |
| 9 | Pensions | The number of retired people follows from REQ-17 to 19. What the fund owns is set so that contributions + its earnings = pensions. In the core there are none |

**With more parts switched on** the order is: children and public services first; then the work left for firms; prices with imported inputs; income, spending and savings; the value of imports, and the one number for exports; then the quantities, recipes, stocks, debt and taxes. A reviewer calculated such a start for 200 random economies; all had one.


Steps 2 to 7 are repeated until nothing changes by more than one part in a billion, at most 1,000 times; then the start is refused. If a step has no answer, for example when leavers are more than the people looking could replace, the start is refused with the
reason. Then the average is spread over people (REQ-10 to 14), and the economy with single people runs until it settles (REQ-13).
In the [core example](core.md), steps 1 to 8 gave a start in which no number moved for 240 months. That was with averages, without single people. Step 9 has not been tried with a fund that owns something.

**Neither check shows that the model describes the real world.** That needs real data, which is stage 2.

## 6. What changes when

One step is **one month** (**decided**). Twenty years are 240 steps. The order below is **proposed**.

| # | What happens | Rules (spec) | Changes |
|---|---|---|---|
| 1 | The change moves to its value for this month | REQ-60 to 63, 114 to 117 | The cause it touches |
| 2 | Firms look at last month: cost, price, margin, recipe, use of drivers, expected demand, plan, machines they want. People update expected risk | REQ-40 to 43, 45, 47, 48, 22, 122 | Plans, prices |
| 3 | Wages move. Some leave jobs; firms dismiss or advertise; people apply, are hired, start retraining, or stop looking | REQ-30 to 39 | Wages, jobs, activity |
| 4 | Firms make sure they can pay wages, materials and machines: cash, a loan, no payout, new shares to present owners; for a new firm, shares to households with money to spare, from savings without last month's income from assets. What is paid for imports and drivers counts here. Who cannot be paid is dismissed before working, and what cannot be paid is not ordered | REQ-45, 46, 50, 114 | Loans, shares, jobs |
| 5 | Production with workers, machines and materials in hand | REQ-36, 41 | Goods in stock |
| 6 | Money comes in: wages (less tax and pension part), welfare, pensions, and all interest | REQ-20, 52, 53, 55, 56, 59 | Wallets |
| 7 | **Each household closes its gap:** it knows its income and what it must pay, and follows the list of section 5, one round per line. Buyers of shares and homes give their offers first, so a sale has a buyer and is paid at once; what is not sold stays | REQ-23, 50, 66 to 68 | Assets, loans |
| 8 | Payments and shopping: needs with rent, loans due, extras. Firms buy materials for next month, and machines; government and outside world buy | REQ-21, 22, 24 to 29, 43, 57, 58, 65, 114, 116 | Goods, wallets |
| 9 | Other trade in homes and shares, and their prices move | REQ-66, 67 | Assets |
| 10 | Firms and the bank settle: profit, tax, loan payments, dividends; who cannot pay shrinks or is rescued | REQ-44, 46, 51 | Cash, loans, machines |
| 11 | Government: debt against its goal, tax rates for next month; base rate; exchange rate | REQ-54, 56, 57 | Debt, rates |
| 12 | Time passes: age, experience, school, retraining, births, deaths, wear. Then the balance check, and the month is recorded | REQ-15 to 19, 29, 38, 70, 71, 79 to 85 | People, machines |

**Materials:** in step 8 a firm buys what this month's plan needs, and keeps `<SPARE>` more in hand, so that a small rise in sales does not stop it.

**When goods are short** (REQ-65): everyone's needs first; then government, materials and machines for firms, extras and exports, all in the same proportion. Money that could not be spent stays in the wallet. Only what was meant for a new product goes to the other products instead, except the new money (REQ-114).

- **No circles inside a month.** Prices depend on demand, and demand depends on prices. To avoid that loop, firms decide by what they saw **last month**, like a
  register in a digital circuit that breaks a combinational loop. The delay is also realistic: nobody knows today's total sales in advance.
- **Firms pay wages before they sell.** So they need cash or a loan, and a firm can fail because it ran out of cash even if it is profitable.
- **Nobody is always first.** When jobs are short, the order of people is drawn at random each month.
- **Everyone has their own luck.** Each random draw depends on the seed, the month, the person and the purpose. Then a change does not reshuffle the luck of people it did not touch, and
  the comparison with the run without a change is fair.

## 7. Beginnings and endings

**Provisional.** Each row says where everything goes, so that nothing disappears.

| Event | What happens | Where the money and the things go |
|---|---|---|
| A child becomes an adult | Gets a profession and looks for work | Leaves with nothing, or with a gift from the household; a setting |
| A new household forms | One adult who leaves home; later two such households, from different families, become one by the matching table | They bring what they own and owe |
| Retirement | Stops working; the pension starts | The pension fund pays the household |
| Death | The person is removed | To the household; if nobody is left, to their children by the parent link, in equal parts; if none, to the government |
| An industry grows, or a new product starts | New machines and jobs | Buyers of its shares and the bank put the money in |
| An industry cannot pay | It closes the part it cannot carry. **What is left of the industry goes on paying the debt,** and the owners get nothing until it is paid | Machines are sold to others who use them, or scrapped. The bank loses only when the whole industry has nothing left; then the old shares are worth nothing |
| A household cannot repay | The bank takes the home if the purpose of the loan was that home | The bank loses what is not covered |
| The bank loses too much | It stops lending; if it owes more than it owns, the owners lose their shares, and the government puts money in and becomes the owner | The government borrows from the central bank, not from the failing bank |
| Birth | A new child, the same number each month, so that the population stays steady (spec, REQ-17) | Costs begin |
| Children left with no adult | They join another household, drawn at random | They bring what they inherited, kept in that household |
| A profession is no longer needed | No firm offers jobs in it | People keep the skills, which still count in the movement table |

## 8. Questions the model must be able to answer

**Proposed**, from section 0 of the spec and the conversation.

1. Who is hurt by a change, and who gains: by profession, age, education, wealth, and mix of professions at home?
2. How far does a change spread to people it did not touch, and by which road: spending, prices, jobs, worry, or children?
3. Does the economy settle, where, and how long does it take?
4. Under which conditions does it end well? What is the smallest thing that turns a bad ending into a good one?
5. Who can move to another profession, who gets stuck, and why: money, skills, age, or no open jobs?
6. How much of a saving in cost reaches buyers, workers and owners?
7. What does a policy change, compared with doing nothing and with giving people the same money? Who pays for it?
8. Which guess decides the answer, and at which value does it turn?
9. What changes if new products appear that need updated skills, and do people then spend more, or only differently?

## 9. Left out on purpose

| Left out | What it may distort |
|---|---|
| Different firms in the same industry | No winners and losers inside an industry; competition is a number, not a struggle |
| Workers and machines replacing each other smoothly | A lower wage does not bring back work that a recipe no longer needs. An option is planned, its rule is not written yet (REQ-49) |
| New kinds of work appearing by themselves | In the model new jobs come from people buying more, or from products and professions the user adds. A result with few new jobs is partly this choice |
| Beginners and experienced people being hit differently | The model cannot show a technology that hurts young workers first. Our research reports such a result for the United States |
| Places and commuting | Moving is easier in the model than in life |
| Separation and remarriage | Households are more stable than in life |
| Illness, unpaid work, part time by choice | Hardship and effort that money does not show |
| People entering or leaving the country | A shortage of workers can be solved only by training |
| Several banks | No competition between banks, and no chain of failures |

## 10. Open questions

| # | Question | Status |
|---|---|---|
| M1 | Do children grow up, become adults and enter the labour market during a run? | AGREED by the owner: Yes, with a switch. At a set age a child becomes an adult, picks a profession, and forms a household |
| M2 | Can households change? | PROVISIONAL: people retire and die, and new households form using the matching table. Births keep the population steady, and families differ in their number of children (**decided**). No separations. Same switch as M1 |
| M3 | Who employs people? | ANSWERED: firms, the bank and the government |
| M4 | What exactly are "assets"? | ANSWERED: home, rental home, shares, pension |
| M5 | What does a household do first when money runs out? | PROVISIONAL: an order is written and can be rearranged; revisit when building |
| M6 | Which taxes exist? | PROVISIONAL: four rates, each may be zero: on wages, on profits, on purchases, and on income from assets |
| M7 | Who pays for each need? | PROVISIONAL: each product has a share paid by the government, from 0 to 1; the household pays the rest |
| M8 | Does spending on a child's education change what they can do as an adult? | YES, at the owner's request: education is in the model. The strength is a setting |
| M9 | Does a household react to risk before a job is lost, or only after? | ANSWERED: before, as an option that can be switched off. See "Caution" |
| M10 | Where does expected risk come from? | PROVISIONAL: from open jobs, dismissals and orders in the same profession in recent months, and less when savings are large. Partners in the same profession are treated as hit together |
| M11 | Who owns firms? | DRAFTED: households, the pension fund and the outside world |
| M12 | Which households own shares at the start? | AGREED by the owner: One setting for concentration, from equal to very concentrated. Every important run is repeated at several values |
| M13 | How simple is the first version (firms per product, number of banks, fixed interest rate)? | ANSWERED by the owner: one firm per product, one bank, a fixed base rate; the rest is in the core, spec 1.10a |
| M14 | Who lends to the government? | PROVISIONAL: the bank, without a limit in stage 1. The central bank only when the bank itself has failed |
| M15 | Does the government react to a change? | ANSWERED by the owner: no. Its welfare rules, purchases and jobs stay as they were. Help is a separate experiment |
| M16 | When does new capacity or a new product appear, and who pays for it? | AGREED by the owner for "new firms". Restated: capacity grows when demand needs it, and a high margin is pressed down by others who want to enter. Paid by cash, a loan, and new shares. A new product comes only from the user (REQ-114), and its first owners are those who pay for it *(proposed)* |
| M17 | Who pays for retraining, and what does the household live on meanwhile? | AGREED by the owner: A setting divides the cost between household, government and firm. Meanwhile the household lives on the other wage, savings and welfare. In the core it costs only time; with a policy of reskilling the government pays (REQ-116) |
| M18 | Who receives the money paid for retraining? | PROVISIONAL: training is a product, made by a firm or a public service, and it employs people. Not in the core. In the first test of reskilling the money buys product Y instead |
| M19 | Do new professions and new products appear only when the user says so? | ANSWERED by the owner: yes, the user assumes them. Otherwise we could not tell a result from an assumption |
| M20 | Do people in retraining count as unemployed? | PROVISIONAL: no, but they are always shown beside unemployment, so they cannot hide |
| M21 | Is there an outside world? | AGREED by the owner: a small one, which only trades. Its exchange rate is Claude's proposal |
| M22 | How are home prices and rents set, and can homes be built? | PROVISIONAL: see spec REQ-66. Homes wear out and are repaired, so building has work in calm times |
| M23 | When do people retire, and whose is the pension? | PROVISIONAL: at the end of working life. Each adult has an account in the pension fund, paid out evenly over the expected years left; what remains is inherited |
| M24 | What if nobody wants to buy what must be sold? | PROVISIONAL: the price falls by a limited step each month until somebody buys. Until then the household goes on to the next step in its order |
| M25 | What does the government do when its debt moves away from its goal? | ANSWERED by the owner: only bookkeeping. All tax rates move in the same proportion, slowly, until the debt stops growing, near a fixed goal (REQ-54) |
| M26 | How does a firm set its price? | PROVISIONAL: cost plus a margin that moves (REQ-42, REQ-47) |
| M27 | Inside one profession, is a senior doing different work, or the same work faster? | ANSWERED by the owner: the same work. A senior costs twice and is worth twice, on a linear scale |
| M28 | Is learning ability linked to family or wealth? | PROVISIONAL: no; a setting |
| M29 | Is necessity the same for every household? | PROVISIONAL: yes |
| M30 | Can a change hit only part of the experience scale? | NO. The owner does not want to deal with juniors separately |
| M31 | What may stay different forever after a permanent change? | ANSWERED by the owner: unemployment and the split between wages and profit. Revised: also the general price level, which stops but is not pushed back, because the government does not react |
| M32 | Does part of the experience count after moving to a close profession? | PROPOSED: yes, by how close the skills are |
| M33 | Does a technology that saves work raise pay directly? | ANSWERED by the owner: no. It lowers the workforce needed for each unit; pay moves only by how scarce workers are |
| M34 | What unemployment does the economy start with? | ANSWERED by the owner: 5% in the normal start; each economy can set another value |
| M35 | Who bears it when a pension or a wage cannot be paid in a month? | PROVISIONAL: wages are never left unpaid, the firm dismisses first. Pensions are cut in proportion for that month, and income support covers the household |
| M36 | When there are too many workers, does pay fall as easily as it rises? | ANSWERED by the owner: yes |
| M37 | Do firms carry loans in calm times? | PROPOSED: yes, a normal loan that is renewed; otherwise the bank empties and cannot lend in a crisis |
| M38 | Do firms use more people when pay falls? | ANSWERED by the owner: not in the core; a recipe needs a fixed amount of work. Later an option, to compare with (REQ-49) |
| M39 | In the core, does the bank lend to families for their daily needs? | ANSWERED by the owner: no. With such loans hardship appears years late ([core example](core.md), section 6) |
