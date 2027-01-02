# Input model: what the user enters

The [data model](data_model.md) says what the simulator **holds** in every month. This page says what the user **writes**. They are not the same: the user writes "500 people in profession A", and the program creates the 500 people.

- **Status: DRAFT, written from the owner's requests of 2027-01-02. Not approved and not reviewed. Adoption, an import of AI and exports were tried once in a small program (section 9); the rest was not.** *Owner* marks what he asked for; the exact form is Claude's proposal.
- It is made for stage 1, with invented numbers. But it has the shape that real data of a real economy, for example Israel, will need in stage 2.
- The [core example](core.md) uses only a small part of it. What is not written is switched off or gets its default.
- All numbers here are invented. The real names (software, teacher) only make the examples clear; the program never knows what a name means.

## 1. Four descriptions

| Description | Holds | Why it is separate |
|---|---|---|
| **Economy** | Skills, professions, people, products, public services, government, bank, ownership, trade with abroad | The world before anything happens. Used again and again |
| **Library** | New professions and new products that may appear one day | A bank to choose from; nothing in it happens by itself |
| **Scenario** | Drivers (AI, fashion, an earthquake), what each one affects, what is taken from the library, and policies | The change. The same economy can meet many |
| **Run** | Months, seeds, options, settings | How to calculate, not what is calculated |

**The number of skills, professions, groups, products and drivers has no limit in the model** (*owner*). More of them only take longer to calculate, and are harder to follow. A cell of a table that is not written is 0.

## 2. The forms an input can have

| Form | For | Example |
|---|---|---|
| Number | Something that stays | `12` |
| **Number over time** | A cause that may move | see below |
| Spread | People who differ | `{average: 0.5, spread: 0.15}`, or shares such as `[10%, 20%, 40%, 20%, 10%]` |
| Table | A link between two lists | Work of each profession in each product |
| Rule | Money the government gives | Condition, amount, duration |

**A number over time** can be written in three ways (*owner*), and every one fits the same place:

| Way | Written | Means |
|---|---|---|
| Steady | `5` | Always 5 |
| Trend | `{start: 5, per_year: -2%}` or `{start: 5, reach: 3, in_years: 10}` | Changes evenly |
| Table | `{month 0: 5, month 12: 4.8, month 24: 4.1}` | Real numbers; between two months a straight line, and after the last one it stays |

**Only causes can have a trend.** The number of teachers, pay, prices or unemployment cannot: they are results. A real series of such numbers is not entered but **compared** with what comes out. That is the best test the model can get in stage 2.

**A trend written in the economy is part of the normal life, with and without the change.** What we want to study belongs in the scenario, otherwise it disappears from the comparison. Stability (REQ-74) is checked with every trend held at its first value.

### How sure are we?

Any number can be written as a guess with three values (*owner asked for defaults*):

```yaml
size: {low: 30%, expected: 60%, high: 80%}
```

| If the user writes | The program uses |
|---|---|
| Three values | These |
| One value, marked `data` with its source | This one only |
| One value, not marked | It is a guess: low = half of it, high = one and a half times, inside what is allowed |

The first run uses the expected values. Then each guess is moved alone to its low and its high, and the result names **the guesses that matter most**. Then 50 random combinations show how often the conclusion holds (REQ-111).

## 3. The economy

### Skills

| Input | Form | Meaning |
|---|---|---|
| name | | A label |
| years to learn | number | How long an **average young person** needs for the whole skill, from 0 to 1 (*owner:* some skills are harder to get) |
| learning ability it asks for | number, 0 to 1, default 0 | Who has less succeeds less often (*owner*). 0 = not used |

```
time of a move (months) = sum over the missing skills (12 * years to learn * missing level) * reference / adaptability
reference               = adaptability of an average young person = average learning ability * (1 + <EDUCATION BONUS> * average education)
chance of success       = as in REQ-34, times min(1, learning ability / the highest ability asked for by the missing skills)
```

Example: a skill takes 3 years, the person misses 0.5 of it. For an average young person: 3 × 12 × 0.5 = 18 months. At the age of 42 adaptability is 15% lower: 21 months. With the numbers of the core (learning ability 0.5, 12 years of education) the reference is 0.68, and the old setting of 24 months is the same as 2.9 years here.

**What a move costs:** during these months the person earns no wage, and the family goes on paying its expenses (*owner*). By default the unemployment benefit goes on until the training ends (REQ-39).

### Professions

| Input | Form |
|---|---|
| name | |
| first going wage: pay of a beginner at the start | number. Later pay is a result |
| skills needed | table: level 0 to 1 in each skill |
| years of education asked for | number |
| a move from one profession to another that differs from the calculation | table, optional |

How many people are in each profession is written once, under the groups.

### Population groups

People are not all the same (*owner*). A group is a name with attributes, for example a community, a region or a level of education. **The model never reads the name, only the attributes.** One group called "everybody" is allowed, and is what the core has.

| Input for each group | Form | Why it can change who is hurt |
|---|---|---|
| people in each profession | table: group × profession | Who a change reaches first |
| adults who do not work and do not look for work | number | One wage in the family, or two |
| education | spread, years | Which professions are open, how long a move takes |
| living alone; children in a family | shares | What the family needs, and who can lean on whom |
| who lives with whom: how often inside the group, and how often inside the profession | two numbers, 0 to 1 | One change can hit both wages |
| tendency to spend | spread | **Savings follow from it.** They are not entered: savings that do not fit the way people spend would move by themselves, without any change |
| part of the ownership of firms | share | Who receives the profit |
| families that start close to the edge | share | Who falls first |

- **Learning ability has the same spread in every group.** We know of no sound measure for whole communities, and a difference typed in here would later look like a finding. Education and starting conditions carry the differences.
- A child belongs to the group of its parents; when they differ, to one of them at random.
- Adults who do not look for work are not counted as unemployed. They are always shown beside it.

**Population:** `steady` (default), or `free`, where the number of children decides and the population grows or shrinks (*owner*). Steady holds for the whole population together. So a group with larger families keeps them, and slowly becomes a larger part of the population, with and without the change. With `free`, a stable economy means that everything stays level **for each person**. How to calculate such a start is not worked out yet.

### Products

| Input | Form | Meaning |
|---|---|---|
| work for one unit | table: product × profession, number over time | In beginner months |
| materials for one unit | table: product × product | |
| machines for one unit | number | |
| necessity | 0 to 1 | From luxury to what nobody can do without |
| normal amount | number over time, for a child, an adult, a retired person | What people want. The number of units made is a **result** |
| reaction to price; competition; first margin | numbers, with defaults | |

"How much free money people have" is not an input. It happens inside the economy, and the necessity says how strongly each product feels it.

### Public services

A public service is not a firm (*owner*). Nobody buys it; the government decides how much there is, and pays.

| Input | Form | Example: school |
|---|---|---|
| for whom | children, adults, retired people, everybody, or a fixed amount | children |
| work for one person served | table: service × profession, **number over time** | 0.05 months of teaching for each child; steady, or a trend such as −1% a year |
| what it buys for one person served | table, number over time | |

```
teachers needed = number of children * work for one child in this month / average level of the teachers
```

So fewer children need fewer teachers, and the user decides whether a child will need more or less of a teacher's time over the years. This is not a reaction of the government to a change (REQ-69): the rule was there before, and goes on.

### Government, bank, ownership

| Input | Form |
|---|---|
| Tax rates: wages, profits, purchases, income from assets | numbers over time. At the start all are multiplied by one number, so that the government is balanced |
| Payments to people: unemployment benefit, child allowance, income support, others | rules: condition, amount, duration |
| What the government buys | table, numbers over time |
| Base interest rate | number over time; loans and deposits by a fixed distance from it |
| How concentrated the ownership of firms is | number, 0 to 1 |

### The outside world

Small on purpose (*owner agreed*): there is one "abroad", and it only trades.

| Input | Form | Meaning |
|---|---|---|
| imports | table: how many units firms need for one unit, what the government buys, or a product that households buy; each with a price abroad over time | AI is one of them |
| exports of each product at the start | number | The start multiplies all of them by one number, so that exports pay for imports |
| price abroad of each of our products | number over time, as a share of its start; default steady | If AI makes software cheaper **everywhere**, this falls too, and we gain no advantage |
| reaction to price | number, **above 1**; default 2 | How strongly buyers abroad react when we are cheaper |

```
units exported   = units at the start * (our price / (price abroad * exchange rate)) ^ (-reaction)
price of imports = price abroad * exchange rate
money abroad     = what foreigners hold in our bank: + imports - exports + interest. Below 0: they owe us
exchange rate    : each month it changes by <RATE SPEED> * (gap + money abroad / (60 * trade)), at most 2%
                   trade = imports + exports in this month, gap = (imports - exports) / trade
```

The exchange rate is the price of foreign money, 1 at the start. When a country buys more abroad than it sells, foreign money becomes more expensive. Then its exports are cheaper for others, imports cost it more, and trade moves back towards balance.

**Why it has to be here.** Claude first proposed to leave it out. In the test the country then paid for AI for 20 years with nothing bringing the money back: foreigners held more money than the whole economy had at the start, and 25 to 40 points fewer adults had a job in many runs. That came from the missing part, not from AI. With a reaction of 1 or less it does not work either, so such a number is refused.

Left out: several countries, people who cross the border, investment from abroad, and tariffs.

## 4. The library: work that does not exist yet

Nobody can say what the new work will be. So it is **imaginary**, also when the rest of the economy is real: *new profession 1*, *new product 1* (*owner*). The user fills a bank of them and chooses from it in a scenario.

| Input for a new profession | Form |
|---|---|
| skills needed, also skills that nobody has yet | levels; a new skill has its years and ability like any other |
| years of education asked for | number |

| Input for a new product | Form |
|---|---|
| work, materials, machines for one unit | as for a product |
| share of the extras it takes, and how much of it is new spending (`<NEW MONEY>`) | guesses |
| how long until it is fully there | years |
| drivers that do not affect it | list. *Fully human value* = AI does not affect it |

**Default bank** (invented; the user changes it):

| | Education | New skill | Years to learn it | Who is close to it |
|---|---|---|---|---|
| New profession 1 | 16 years | 0.7 | 4 | People from professions with much study |
| New profession 2 | 12 years | 0.5 | 2 | Many |
| New profession 3 | none | 0.3 | 0.5 | Almost everybody |

*New product 1, 2 and 3* each need mostly the profession with the same number. The rules for how a new product starts are in [New products, and policies](extensions.md). A result with new products is always shown beside the same scenario without them.

## 5. The scenario

### Drivers

A **driver** is something from outside that affects the economy: AI, fashion, an earthquake (*owner*; he called them elements). It has a name, a strength over time, and a list of what it affects. AI is a driver like all others.

| Input of a driver | Form | Meaning |
|---|---|---|
| name | | A label |
| strength | number over time, default 1 | How much of its full effect it can have by then. 0 = nothing |
| effects | list | See the next table |
| supply | optional | If it has to be paid for, as AI has |

**One number for "sensitive to AI" is not enough**, because it does not say what happens. So each effect says what it touches:

| Effect | What it touches | Example |
|---|---|---|
| `less_work` | Work for one unit, by profession. A negative size means more work | Software needs 60% less programming |
| `new_skills` | The same amount of work, but it asks for an updated profession | Teachers who can work with AI |
| `want_moves` | Part of what people want goes from one product to another | From legal advice to an AI service |
| `want_changes` | How much people want | Fashion |
| `price_abroad` | The price of our product in other countries | AI makes software cheaper everywhere |
| `machines_lost` | A part of the machines | Earthquake |

Each effect says **where**: a product or a public service, and for work also the profession. It can be written for a profession **everywhere**; a line for one product then replaces it there. `less_work` and `new_skills` can be written for the same work.

Price, pay, jobs, and whether people buy more because something became cheaper are **not** entered. They follow.

### How fast: adoption

Three different questions, which are easily mixed (*owner:* software fast, banking slower, agriculture slower and lower, plumbing almost nothing):

| Question | Input |
|---|---|
| How much can it change here? | `size`, for those who use it |
| How fast does this industry take it? | `start` after, `years` until full use, `up_to` which part of the industry |
| Is it worth the money? | Nothing. The model calculates it every month |

```
b = money saved on one unit by using it   = old work * size * strength * going wage, added over the professions
k = price of the driver for one unit      = units of it needed * its price in this month, in our money
worth it for  = (1 + <DIFFERENCES> - k / b) / (2 * <DIFFERENCES>)           kept between 0 and 1
pace          = up_to / (12 * years)
aim           = up_to * worth it for                                       0 before `start`
use           moves towards the aim, by at most the pace each month, up or down
work for one unit = old work * (1 - use * size * strength)
price paid for the driver = k * use
```

- **Why "worth it for" is a part and not yes or no.** One firm stands for a whole industry, and inside it some gain more than others: their gain is spread evenly between `1 − <DIFFERENCES>` and `1 + <DIFFERENCES>` times the average. So when the price falls, more of them join.
- **Firms are slow also when it pays.** Nothing is faster than the pace.
- **A brake that nobody enters:** when people lose jobs and pay falls, `b` falls too, and it is worth less.
- If it costs nothing, `k` is 0, and only the pace counts. For `new_skills` and `want_moves` nothing is saved on work, so they also follow only the pace.

**Check by hand.** Work for one unit 1 month, going wage 10, size 60%: `b` = 6. With `<DIFFERENCES>` 0.5:

| Price of AI for one unit | k / b | Worth it for |
|---|---|---|
| 3 | 0.5 | all |
| 4.5 | 0.75 | 75% |
| 6 | 1 | 50% |
| 9 | 1.5 | nobody |

With `start` 1 year, `years` 7 and `up_to` 100%, the pace is 1.19% a month: after 4 years 43% of the industry uses it, if it pays for all.

**What this cannot show:** that the early ones win against the late ones, because there is one firm for each industry.

### The same work with new skills

For teachers, for example (*owner:* the same number of people, but some do not adapt, are dismissed, and others are hired):

1. The user names the old profession and the updated one, with its new skills.
2. As the use grows, the same part of the jobs asks for the updated profession.
3. Who holds such a job learns **while working**, and is paid. It takes the time of a move between the two professions, divided by `<LEARNING AT WORK>` (0.5: twice as long). The chance to succeed is that of the move.
4. Who succeeds stays, with the experience that a close profession keeps. Who fails, or needs longer than `<TIME TO ADAPT>` months, is dismissed.
5. The free jobs are advertised for the updated profession. Pay then follows from how scarce it is.

So here dismissal is **not** at random. This is the only exception to REQ-31.

### Who supplies the driver

**Decided by the owner: the supplier of AI can be abroad, and then AI is an ordinary import:** a cost. The user enters its price over time, in foreign money; it can rise or fall. Firms, and the government for its services, pay it, and the money leaves the country. How a country pays for what it imports is in "The outside world", section 3.

| Input | Form |
|---|---|
| price abroad | number over time |
| units needed for one unit of a product, or for one person served | table |

A supplier inside the economy is an ordinary product in the materials table. Then its jobs and profits stay here.

**What a driver costs lowers the saving.** In the price rule (REQ-42) the saving of a new recipe is the work saved *less* what is paid for the driver. Only the rest is divided between buyers and the firm.

### Policies and other changes

Policies (REQ-115 to 117) are written in the scenario too. Every simple change of REQ-60, such as "this product needs 40% less work of A, over 5 years", is a driver with one effect and no price.

## 6. One example

Invented and shortened. It shows the form; it has not been run.

```yaml
# economy.yaml
skills:
  study:     {years: 6}
  software:  {years: 3}
  hands:     {years: 2}
  teaching:  {years: 2}
professions:
  programmer: {wage: 20, education: 15, skills: {study: 0.5, software: 0.8}}
  clerk:      {wage: 12, education: 12, skills: {study: 0.3, software: 0.2}}
  farmer:     {wage: 9,  education: 0,  skills: {hands: 0.6}}
  plumber:    {wage: 13, education: 0,  skills: {hands: 0.8}}
  teacher:    {wage: 11, education: 15, skills: {study: 0.5, teaching: 0.7}}
groups:
  group_1:
    people: {programmer: 150, clerk: 250, farmer: 50, plumber: 100, teacher: 60}
    not_looking: 90
    education: {average: 14, spread: 2}
    alone: 20%
    children: {couples: [10%, 20%, 40%, 20%, 10%], alone: [80%, 15%, 5%, 0%, 0%]}
    partner_inside: {group: 0.9, profession: 0.3}
    tendency_to_spend: {average: 0.5, spread: 0.1}
    owns: 90%
    close_to_the_edge: 5%
  group_2:
    people: {programmer: 20, clerk: 90, farmer: 60, plumber: 80, teacher: 40}
    not_looking: 130
    education: {average: 11, spread: 2}
    alone: 10%
    children: {couples: [5%, 10%, 20%, 25%, 40%], alone: [90%, 10%, 0%, 0%, 0%]}
    partner_inside: {group: 0.95, profession: 0.2}
    tendency_to_spend: {average: 0.7, spread: 0.1}
    owns: 10%
    close_to_the_edge: 25%
population: steady
products:
  software: {work: {programmer: 0.4}, machines: 5, necessity: 0.1, normal: {adult: 0.5}}
  banking:  {work: {clerk: 0.3, programmer: 0.02}, machines: 10, necessity: 0.6, normal: {adult: 0.8}}
  food:     {work: {farmer: 0.1, clerk: 0.02}, machines: 15, necessity: 0.9, normal: {adult: 1.0, child: 0.5}}
  repairs:  {work: {plumber: 0.5}, machines: 5, necessity: 0.5, normal: {adult: 0.3}}
machines_are_made_of: repairs
public_services:
  school: {for: children, work: {teacher: {start: 0.23, per_year: 0%}}}
government:
  taxes: {wages: 20%, profits: 25%, purchases: 10%, income_from_assets: 20%}
  payments:
    - {name: unemployment benefit, condition: looking for work, amount: 50% of last wage, months: 12}
    - {name: child allowance, condition: child, amount: 50% of needs, until_age: 22}
    - {name: income support, condition: income below needs, amount: up to 70% of needs}
bank: {base_rate: 2%}
ownership: {concentration: 0.6}
outside_world:
  imports: {government: {medicine: {units: 20, price_abroad: 10}}}
  exports: {software: {units: 10}, food: {units: 5}}
  reaction_to_price: 2
```

```yaml
# scenario.yaml
drivers:
  ai:
    strength: {start: 0.5, reach: 1, in_years: 5}
    supply: {from: abroad, price_abroad: {low: {start: 10, per_year: -20%}, expected: {start: 10, per_year: -5%}, high: {start: 10, per_year: +10%}}}
    effects:
      - {effect: less_work,  where: software, profession: programmer, size: 60%, start: 0, years: 2,  up_to: 100%, units: 0.1}
      - {effect: less_work,  where: banking,  profession: clerk,      size: 60%, start: 1, years: 7,  up_to: 100%, units: 0.08}
      - {effect: less_work,  where: food,     profession: farmer,     size: 30%, start: 3, years: 12, up_to: 70%,  units: 0.01}
      - {effect: less_work,  where: repairs,  profession: plumber,    size: 2%,  start: 3, years: 12, up_to: 100%, units: 0.002}
      - {effect: new_skills, where: school,   profession: teacher, becomes: teacher_with_ai, start: 1, years: 6, up_to: 100%, units: 0.002}
from_the_library: [{product: new_product_2, after_years: 3}]
updated_professions:
  teacher_with_ai: {wage: as teacher, education: 15, skills: {study: 0.5, teaching: 0.7, software: 0.2}}
```

```yaml
# run.yaml
months_before_the_change: 120
months_after_the_change: 240
seeds: {population: 10, events: 1}
options: {passing_of_time: on, outside_world: on}
```

## 7. What is never entered

| Result | Comes from |
|---|---|
| Prices | Cost and margin |
| Pay after the start | How scarce each profession is |
| Jobs, unemployment, how many teachers there are | Work needed, and the people who can do it |
| How much is made and sold | What people want and can pay |
| Profit, savings, debt | The flows of money |
| Exports, the exchange rate, money owed abroad | Prices here and abroad |
| How many firms use AI in a given month | Pace, price and pay |
| Hardship and inequality | Everything above |

## 8. What is refused, with a message that says where

- Shares that do not add up to 100%, or a part of the ownership that is missing
- A profession, skill, product or group that is used but not described, or a profession that nobody can enter
- A number of people in a profession that cannot fill the jobs of the public services
- A trend or an effect on a result
- A product in the needs that nobody makes
- Two effects that together take more than all the work of a unit
- Family shares that cannot keep the population steady

## 9. First test

A throwaway program, not in the repo and not reviewed: the core economy with 1,000 people, where half of what the government buys of X is exported instead, and the government imports for the same money. So trade is small here, about 7% of production. AI from abroad does half of the work of A in X, and is taken up over 5 years. 6 runs each; money balanced in every month. **Sizes mean nothing; no forecast.** Compared with no change:

| Price of AI, as a share of the work it saves | Used after 10 / 20 years | Adults with a job, year 3 / 10 / 20, points | What an average family can buy, year 10 / 20 |
|---|---|---|---|
| 0, free | 100 / 100% | −5 / −5 / −5 | +20 / +24% |
| 0.25 | 95 / 88% | −5 / −9 / 0 | −6 / +2% |
| 0.5 | 36 / 37% | −6 / −1 / +1 | −10 / −3% |
| 0.75 | 12 / 18% | −6 / +1 / +1 | −6 / −2% |
| First 1.4, then falls to 0.3 in 10 years | 71 / 76% | −1 / −8 / +2 | −7 / +3% |
| First 0.3, then rises to 1.4 | 0 / 0% | −7 / −1 / +1 | −7 / 0% |

What to check, and not to believe yet:

- **The price of AI changes the kind of result, not only its size.** Free AI makes things cheaper and leaves fewer jobs. AI that has to be paid for brings jobs back, because somebody must make the exports that pay for it. But then people can buy less for many years.
- Its price in our money rises with the exchange rate, so an industry that began to use it can stop.
- In such a small trade the exchange rate had to double. With more trade it would move less. Not tried.
- A slower exchange rate (0.01) gave 12 points fewer jobs in year 10 instead of 1. So `<RATE SPEED>` can decide the result for many years.

**People who have to learn while working** (200,000 invented people, one calculation): with 0.2 missing of a skill of 3 years, 22% do not manage, 15% of the young and 30% of those above 50. With 0.4 missing it is 91%. So the rule jumps: `<TIME TO ADAPT>` decides almost alone. To be discussed.

**Not tried:** population groups, public services that follow the children, skills with years in the whole economy, the library, wants that move, several drivers together.

## 10. What is open

| # | Question |
|---|---|
| I1 | Is a simple exchange rate right, and how fast should it move? `<RATE SPEED>` |
| I2 | A start for an economy whose population grows |
| I3 | Who does not adapt: by `<TIME TO ADAPT>`, which jumps, or should the user enter the share of people who do not manage? |
| I4 | What was not tried in section 9 |
