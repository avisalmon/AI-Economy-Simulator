# Data model

> Status: **draft in progress**, started at the owner's request while section 0 of the spec still waits for approval. Done so far: households and people. **Needs the owner's approval before the full spec is written.**

## 1. Picture

Only the household part exists so far. Firms, products, professions and the bank come next.

```
Household  1 ──< 1..N  Person ──┬── Adult   N >── 1  Profession
(the shared wallet)             │           N >── 0..1  job (with whom: open, M3)
     ▲                          └── Child   (no job, no wealth, costs money)
     │ child allowance, per child
Government
```

## 2. Agents

Status words: **decided** (the owner said so), **proposed** (Claude's suggestion, not confirmed yet).

### Household: the shared wallet

One or more adults, and any number of children. Everything that is shared is here, and only here.

| Field | Type | Unit | Meaning | Status |
|---|---|---|---|---|
| members | list of Person | | Who belongs to it | decided |
| savings | stock | money | Cash that can be used at once | decided |
| assets | stock | money | Things owned that bring in income; details open | decided |
| debt | stock | money | What it owes | decided |

Calculated, never stored: **household income** = wages of its adults + income from assets + allowances and benefits − taxes.
**Household needs** = the sum of the needs of its members, plus what is shared, such as housing.
**Net wealth** = savings + assets − debt.

### Person: an individual

| Field | Type | Unit | Who | Meaning | Status |
|---|---|---|---|---|---|
| household | link | | all | Exactly one | decided |
| needs profile | link | | all | How much money this person needs; see below | proposed form |
| age | number | years | all | | decided |
| profession | link | | adult | Profession A, B, ... | decided |
| experience | number | years | adult | In the current profession | decided |
| skill | number | 0 to 1 | adult | How good they are at the work | proposed scale |
| adaptability | number | 0 to 1 | adult | How able they are to change profession | proposed scale |
| job | link or none | | adult | None means not working | decided |
| wage | flow | money per period | adult with a job | Paid into the household's savings | decided |

**Child:** a person with no profession, no job, no wage and no wealth. A child adds to the household's needs, and the household receives
a child allowance for it.

**A person never holds money.** Only the household does. This keeps one place for each amount, so nothing is counted twice.

### Needs profile: how much money a person needs

A general rule that the user defines, used for children and adults alike. Nothing about children is fixed in the model itself.

| Field | Type | Unit | Meaning | Status |
|---|---|---|---|---|
| name | text | | For example "child 1", "adult 1" | proposed |
| need | list of (category, age from, age to, amount) | money per period | How much is needed, by category and age. Categories are only labels the user chooses, for example living or education | proposed form |
| can be cut | share per category | 0 to 1 | How much of it can be given up when money is short | proposed |

The simplest profile is one category with one amount for all ages. The general principle (a model of how much money it takes to support a child, for
education and the like) is **decided**; this form of it is proposed.

### Government (only what the household part needs so far)

Pays a child allowance per child. The money has to come from somewhere, so the government also needs income, which means taxes. Details open.

## 3. Relationships, in words

- Each person follows one needs profile. One profile serves many people.
- A household has one or more people. A person belongs to exactly one household.
- An adult has one profession. A profession has many adults.
- An adult has one job or none. The wage belongs to the job; the money goes to the household.
- The government pays each household an allowance for each of its children.

### Why it is built this way: one change, three outcomes

Illustration with invented numbers, before any benefits. In both families each adult earns 10 per period, the family spends 16, and has saved 24.

| What happens | Income | Short by | Savings last |
|---|---|---|---|
| Nobody loses a job | 20 | nothing; saves 4 | grows |
| One partner loses a job | 10 | 6 per period | 4 periods |
| Both lose their jobs | 0 | 16 per period | 1.5 periods |

Losing twice the income makes the savings run out almost three times faster. It follows that **how professions are spread inside households matters**:
two partners in profession A are hit together, while partners in A and B protect each other. A model of separate individuals cannot show this.

## 4. Who owns and who owes

_(Balance sheet matrix: one column per agent, one row per asset or debt. Every financial row adds up to zero.)_

## 5. How money moves in one period

_(Flow matrix: who pays whom, for what. Every row and every column adds up to zero.)_

## 6. What changes when

_(Order of events in one period. For each event: what it reads and what it changes.)_

## 7. Beginnings and endings

_(What happens when a person retires or dies, a firm goes bankrupt, a debt is not repaid, an occupation disappears. Who gets what is left?)_

## 8. Questions the model must be able to answer

_(Taken from the spec. If one is awkward to answer, the model needs work.)_

## 9. Left out on purpose

_(What we do not model, and what that could distort.)_

## 10. Open questions

| # | Question | Status |
|---|---|---|
| M1 | Do children grow up, become adults and enter the labour market during a run? It matters over 10-20 years | OPEN |
| M2 | Can households change: couples form or separate, children are born, people retire or die? | OPEN |
| M3 | Who employs people: individual firms, or one combined producer per product? | OPEN |
| M4 | What exactly are "assets": a home, shares in firms, or one general kind at first? Shares must be owned by someone for profits to have a destination | OPEN |
| M5 | What does a household do first when money runs out: cut spending, use savings, sell assets or borrow? | OPEN |
| M6 | Which other government payments exist, for example unemployment benefit, and which taxes pay for them? | OPEN |
| M7 | Who pays for each need: the household, the government, or both? Education is the obvious case | OPEN |
| M8 | Does money spent on a child's education change the skill they have as an adult? Only relevant if children grow up (M1) | OPEN |

