# Input model: what the user enters

The [data model](data_model.md) says what the simulator **holds** in every month. This page says what the user **writes**. They are not the same: the user writes "500 people in profession A", and the program creates the 500 people.

- **Status: DRAFT, corrected on 2027-01-02 after ten reviewers read it.** Not approved. Adoption, AI as an import, exports and the exchange rate were tried again after the corrections (section 9). The rest was never tried. *Owner* marks what he asked for; the exact form is Claude's proposal.
- **Parts marked *later* join near the end** (spec, 1.10a): population groups, public services that follow the population, the same work with new skills, the library.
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
| Spread | People who differ | `{average: 0.5, spread: 0.15}`, evenly `{from: 0.3, to: 0.7}`, or shares such as `[10%, 20%, 40%, 20%, 10%]` |
| Table | A link between two lists | Work of each profession in each product |
| Rule | Money the government gives | Condition, amount, duration |

**A number over time** can be written in three ways (*owner*), and every one fits the same place:

| Way | Written | Means |
|---|---|---|
| Steady | `5` | Always 5 |
| Trend | `{start: 5, per_year: -2%}` or `{start: 5, reach: 3, in_years: 10}` | The first changes by the same part every month, so that a year makes 2%; the second in a straight line |
| Table | `{month 0: 5, month 12: 4.8, month 24: 4.1}` | Real numbers; between two months a straight line, and after the last one it stays |

**Only causes can have a trend.** The number of teachers, pay, prices or unemployment cannot: they are results. A real series of such numbers is not entered but **compared** with what comes out. That is the best test the model can get in stage 2.

**A trend written in the economy is part of the normal life, with and without the change.** What we want to study belongs in the scenario, otherwise it disappears from the comparison. Stability is checked twice: with every trend held still, and with the trends moving (REQ-74). This matters: in a test by a reviewer, 1% less work a year in the normal life raised unemployment from 5% to 12% in 20 years, without any change.

**Months of a scenario are counted from the moment the change begins,** and months of the economy from the start of the run.

### How sure are we?

Any number can be written as a guess with three values (*owner asked for defaults*):

```yaml
size: {low: 30%, expected: 60%, high: 80%}
```

| If the user writes | The program uses |
|---|---|
| Three values | These. Only such numbers are varied |
| One value | This one only. It can carry its source: `{value: 20, source: "..."}` |

Parts that must add up to 100% are never varied one alone. Settings are varied by their range in the spec, 1.14.

The first run uses the expected values. Then each guess is moved alone to its low and its high, and the result names **the guesses that matter most**. The three that matter most are run in all combinations of low and high, and the result says **at which value the answer turns** (REQ-132). Then at least 60 random combinations show how often the conclusion holds (REQ-88, 111).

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
| `beginner_wage`: the first going wage, pay of a beginner at the start | number. Later pay is a result |
| skills needed | table: level 0 to 1 in each skill |
| years of education asked for | number |
| a move from one profession to another that differs from the calculation | table, optional |

How many people are in each profession is written once, under the groups.

### Population groups *(one group in the first version, several later)*

People are not all the same (*owner*). A group is a name with attributes, for example a community, a region or a level of education. **The model never reads the name, only the attributes.** One group called "everybody" is allowed, and is what the core has.

| Input for each group | Form | Why it can change who is hurt |
|---|---|---|
| people in each profession | table: group × profession | Who a change reaches first |
| adults who do not work and do not look for work | number | One wage in the family, or two |
| education | spread, in **effective years**, for each profession in the group; if not written, what the profession asks for | Which professions are open, how long a move takes |
| living alone; children in a family | shares; for the children also `children_in_total`, one number for the group, spread at random | What the family needs, and who can lean on whom |
| who lives with whom: how often inside the group, and `sorting` by profession: this share of the couples is matched inside the profession, the others at random (data model) | two numbers, 0 to 1 | One change can hit both wages |
| tendency to spend | spread | **Savings follow from it.** They are not entered: savings that do not fit the way people spend would move by themselves, without any change |
| part of the ownership of firms | share | Who receives the profit |
| families that start close to the edge | share | Who falls first |

- **Effective years** means what people can really do, not how long they sat in school. In Israel, for example, tests of adult skills show gaps between communities that years of study alone do not explain ([Bank of Israel](https://boi.org.il/en/communication-and-publications/press-releases/skills-of-israel-s-population-by-international-comparison-initial-findings-of-the-2022-2023-piaac-survey/), found by a reviewer). With equal years the model would let all move equally easily.
- **Learning ability has the same spread in every group,** written once for the whole economy: `learning_ability: {average: 0.5, spread: 0.15}`. We know of no sound measure for whole communities, and a difference typed in here would later look like a finding. Education and starting conditions carry the differences.
- A child belongs to the group of its parents; when they differ, to one of them at random.
- Adults who do not look for work are not counted as unemployed. They are always shown beside it. They live in households like everybody else, and the same share of each group's new adults does not look for work; otherwise the number of workers would grow by itself.

**Population:** `steady` (default), or **births for each adult as a number over time** (*owner:* fewer children, fewer teachers). The start uses the first value. A group with larger families keeps them, and slowly becomes a larger part of the population, with and without the change. What the government buys and employs, and the goal of its debt, are then for each person. An economy that already grows at the start is not supported yet.

### Products

| Input | Form | Meaning |
|---|---|---|
| work for one unit | table: product × profession, number over time | In beginner months |
| materials for one unit | table: product × product | |
| machines for one unit | number | |
| necessity | 0 to 1 | From luxury to what nobody can do without |
| normal amount | number over time, for a child, an adult, a retired person | What people want. The number of units made is a **result** |
| reaction to price; first margin | numbers; defaults 1 and 0.12 | |
| part of it that the government pays | 0 to 1, default 0 | |

"How much free money people have" is not an input. It happens inside the economy, and the necessity says how strongly each product feels it.

### Public services *(later)*

A public service is not a firm (*owner*). Nobody buys it; the government decides how much there is, and pays.

| Input | Form | Example: school |
|---|---|---|
| for whom | children, adults, retired people, everybody, or a fixed amount | children |
| work for one person served | table: service × profession, **number over time** | 0.05 months of teaching for each child; steady, or a trend such as −1% a year |
| what it buys for one person served | table, number over time | |

```
teachers needed = number of children * work for one child in this month / average level of the teachers
```

At the start this work is multiplied by one number, as in the recipes of products, so that teachers begin with the same unemployment as everybody; the number is shown. Without it, a profession that works only for the government would start with any unemployment.

So fewer children need fewer teachers, and the user decides whether a child will need more or less of a teacher's time over the years. This is not a reaction of the government to a change (REQ-69): the rule was there before, and goes on.

### Government, bank, ownership

| Input | Form |
|---|---|
| Tax rates: wages, profits, purchases, income from assets | numbers over time. At the start all are multiplied by one number, so that the government is balanced |
| Payments to people: unemployment benefit, child allowance, income support, others | rules: condition, amount, duration |
| What the government buys | table, numbers over time |
| Jobs of the government outside the public services, and of the bank | table: number of people by profession |
| Base interest rate | number over time; loans and deposits by a fixed distance from it |
| How concentrated the ownership of firms is | number, 0 to 1. With groups, first the part of each group, and then this number inside the group |

### The outside world

Small on purpose (*owner agreed*): there is one "abroad", and it only trades.

| Input | Form | Meaning |
|---|---|---|
| imports | table: how many units firms need for one unit, what the government buys, or a product that households buy; each with a price abroad over time | AI is one of them |
| exports of each product at the start | number, **at least one above 0** | The start multiplies all of them by one number, so that exports pay for imports. Without any export nothing could ever pay for AI, so such a description is refused |
| price abroad of each of our products | number over time, as a share of its start; default: falls by the same part and at the same pace as the saving here | AI makes software cheaper **everywhere**, so by default we gain no advantage. An advantage has to be written |
| reaction to price | number, **at least 1.5**; default 2 | How strongly buyers abroad react when we are cheaper. Below that the exchange rate hardly works, or runs away |
| fixed: units or money | for each import, default units | What buyers here do when foreign money gets dearer: buy the same amount, or spend the same. **It can turn the sign of jobs,** so after an import of AI both are shown |

```
units wanted     = units at the start * ((our price / our first price) / (price abroad * exchange rate)) ^ (-reaction)
price of imports = price abroad * exchange rate
money abroad     = what foreigners hold in our bank: + imports - exports + interest. Below 0: they owe us
exchange rate    : each month it changes by <RATE SPEED> * (gap + money abroad / (60 * trade)), at most 2%
                   trade = imports + wanted exports in this month, gap = (imports - wanted exports) / trade
```

The exchange rate is the price of foreign money, 1 at the start. When a country buys more abroad than it sells, foreign money becomes more expensive. Then its exports are cheaper for others, imports cost it more, and trade moves back towards balance.

`Price abroad` is a share of its start. **Wanted** exports count, also when goods were missing; money moves only for what was delivered. Otherwise a shortage here pushes the rate up without end. Foreigners get the deposit rate on their money, and pay it when they owe us. If the rate leaves 0.2 to 5, the run is marked *this country cannot pay for its imports*, and is not read as an effect of the driver.

**Why it has to be here.** Claude first proposed to leave it out. In the test the country then paid for AI for 20 years with nothing bringing the money back: foreigners held more money than the whole economy had at the start, and 25 to 40 points fewer adults had a job in many runs. That came from the missing part, not from AI. With a reaction of 1 or less it does not work either, so such a number is refused.

Left out: several countries, people who cross the border, investment from abroad, and tariffs.

## 4. The library: work that does not exist yet *(later; until then it is written in the scenario)*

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

| | Education | Skills it needs | First wage |
|---|---|---|---|
| New profession 1 | 16 years | study 0.6, new skill (4 years) 0.7 | average of the others |
| New profession 2 | 12 years | study 0.3, new skill (2 years) 0.5 | the same |
| New profession 3 | none | hands 0.3, new skill (half a year) 0.3 | the same |

*New product 1, 2 and 3* each need mostly the profession with the same number. The rules for how a new product starts are in [New products, and policies](extensions.md). A result with new products is always shown beside the same scenario without them.

## 5. The scenario

### Drivers

A **driver** is something from outside that affects the economy: AI, fashion, an earthquake (*owner*; he called them elements). It has a name and a list of what it affects. AI is a driver like all others. If it has to be paid for, it also has a supply (below).

**One number for "sensitive to AI" is not enough**, because it does not say what happens. So each effect says what it touches:

| Effect | What it touches | Example |
|---|---|---|
| `less_work` | Work for one unit, by profession. A negative size means more work | Software needs 60% less programming |
| `new_skills` | The same amount of work, but it asks for an updated profession | Teachers who can work with AI |
| `less_material` | Materials for one unit. For a firm that now asks AI instead of its lawyer | Legal advice bought by firms |
| `want_moves`: `from`, `to` | `size` of the **extras** that people spend on the first product goes to the second. What they *need* stays. The second is a product or an import like any other, with its price | From legal advice to an AI service |
| `want_changes` | The normal amount, by `size` | Fashion |
| `spend_less` | All extras, by `size`, for some months | Fear |
| `price_abroad` | The price of our product in other countries | AI makes software cheaper everywhere |
| `machines_lost` | `size` of the machines, once | Earthquake |

Other causes in the list of the data model, such as tax rates, benefits or the cost of a move, are written with their own name and the new value.

Each effect says **where**: a product or a public service, and for work also the profession. `want_...` and `spend_less` can be for one group only. It can be written for a profession **everywhere**; a line for one product then replaces it there. `less_work` and `new_skills` can be written for the same work.

Price, pay, jobs, and whether people buy more because something became cheaper are **not** entered. They follow.

### How fast: adoption

Three different questions, which are easily mixed (*owner:* software fast, banking slower, agriculture slower and lower, plumbing almost nothing):

| Question | Input |
|---|---|
| How much can it change here? | `size`, for those who use it |
| How fast does this industry take it? | `start` after, `years` until full use, `up_to` which part of the industry |
| Is it worth the money? | Nothing. The model calculates it every month |

```
b = money saved on one unit by an average user  = old work * size * going wage, added over the professions
k = price of the driver for one unit            = price share * (b at the start) * its price index * exchange rate
worth it for  = (1 + <DIFFERENCES> - k / b) / (2 * <DIFFERENCES>)            kept between 0 and 1; without a price: 1
pace          = up_to / (12 * years)
aim           = up_to * worth it for                                        0 before `start`
use           moves towards the aim, by at most the pace each month, up or down
gain of users = 1 + <DIFFERENCES> * (1 - use / up_to)                       those who gain most join first; **without `supply`: 1**
work for one unit          = old work * (1 - use * size * gain of users)
money saved on one unit    = b * use * gain of users - k * use
```

The price, the wage and the exchange rate are those of last month. It is decided in step 2. What a firm pays for the driver is counted in step 4 with its other needs for money, paid in step 8, and is part of cost and profit.

**The price of a driver** is written as a **share of the work it saves at the start** (`price_share`: 0 is free, 0.5 is half), and how it changes. So nobody has to think in units of AI.

- **Why "worth it for" is a part and not yes or no.** One firm stands for a whole industry, and inside it some gain more than others: their gain is spread evenly between `1 − <DIFFERENCES>` and `1 + <DIFFERENCES>` times the average. So when the price falls, more of them join. A size with `size × (1 + <DIFFERENCES>)` above 100% is refused.
- **Firms are slow also when it pays.** Nothing is faster than the pace.
- **A brake that nobody enters:** when people lose jobs and pay falls, `b` falls too, and it is worth less.
- **A driver with a price that saves nothing** (`b` is 0 or less) is not used. If it costs nothing, only the pace counts. For `new_skills` and `want_moves` nothing is saved on work, so they also follow only the pace.

**A simple change has no supply,** so it moves in equal steps: halfway through "40% less over 5 years" the work is 20% less, and a size up to 100% is allowed. This is how the core example was calculated.

**Check by hand.** Work for one unit 1 month, going wage 10, size 60%: `b` = 6. With `<DIFFERENCES>` 0.5:

| Price of AI for one unit | k / b | Worth it for |
|---|---|---|
| 3 | 0.5 | all |
| 4.5 | 0.75 | 75% |
| 6 | 1 | 50% |
| 9 | 1.5 | nobody |

With `start` 1 year, `years` 7 and `up_to` 100%, the pace is 1.19% a month: after 4 years 43% of the industry uses it, if it pays for all.

**What this cannot show:** that the early ones win against the late ones, because there is one firm for each industry.

### The same work with new skills *(later)*

For teachers, for example (*owner:* the same number of people, but some do not adapt, are dismissed, and others are hired):

1. The user names the old profession and the updated one, with its new skills.
2. As the use grows, the same part of the jobs asks for the updated profession.
3. Who holds such a job learns **while working**, and is paid. It takes the time of a move between the two professions.
4. **The user enters the share who do not manage,** with a low and a high value. Those with the lowest adaptability fail first; they are dismissed evenly over that time. The others stay, with the experience that a close profession keeps.
5. The free jobs are advertised for the updated profession. Pay then follows from how scarce it is.

An earlier rule calculated who fails from the time it takes. It jumped from 22% to 91% when the missing part of the skill doubled, so the rule decided, and not the user.

So here dismissal is **not** at random. This is the only exception to REQ-31.

### Who supplies the driver

**Decided by the owner: the supplier of AI can be abroad, and then AI is an ordinary import:** a cost. The user enters its price over time, in foreign money; it can rise or fall. Firms, and the government for its services, pay it, and the money leaves the country. How a country pays for what it imports is in "The outside world", section 3.

| Input | Form |
|---|---|
| `price_share` | the price at the start, as a share of the work it saves |
| `per_year`, or a table | how the price changes |

A supplier inside the economy is an ordinary product in the materials table. Then its jobs and profits stay here.

**What a driver costs lowers the saving.** In the price rule (REQ-42) the saving is the work saved *less* what is paid for the driver. What the firm keeps of it stands in an account of its own, and leaves the margin when the driver is no longer used.

### Policies and other changes

**A simple change** (REQ-60), such as "this product needs 40% less work of A, over 5 years", is a driver with one effect and no supply. **Every effect may say how long it stays:** `lasts_months`; without it, for good. So a push of 3 months can be written.

**Policies** (REQ-115 to 117) are a list in the scenario:

```yaml
policies:
  training:
    help: reskilling            # the ones of the first version: reskilling, higher_benefit
    start_month: 0
    lasts_months: always
    after_months: 3             # without work
    time: {low: 0.75, expected: 0.5, high: 0.5}      # part of the usual time
    failures: {low: 0.5, expected: 0, high: 0}       # part of the usual failures
    cost_a_month: 6             # money for each person in training
    paid_by: debt               # or: taxes_at_once
compare_with: [nothing, same_money_to_people, same_money_on_goods]     # always all three
```

## 6. One example

Invented and shortened. It shows the form; it has not been run.

```yaml
# economy.yaml
format: 1
skills:
  study:     {years: 6}
  software:  {years: 3}
  hands:     {years: 2}
  teaching:  {years: 2}
professions:
  programmer: {beginner_wage: 20, education: 15, skills: {study: 0.5, software: 0.8}}
  clerk:      {beginner_wage: 12, education: 12, skills: {study: 0.3, software: 0.2}}
  farmer:     {beginner_wage: 9,  education: 0,  skills: {hands: 0.6}}
  plumber:    {beginner_wage: 13, education: 0,  skills: {hands: 0.8}}
  teacher:    {beginner_wage: 11, education: 15, skills: {study: 0.5, teaching: 0.7}}
groups:
  group_1:
    people: {programmer: 150, clerk: 250, farmer: 50, plumber: 100, teacher: 60}
    not_looking: 90
    education: {average: 14, spread: 2}
    alone: 20%
    children: {couples: [10%, 20%, 40%, 20%, 10%], alone: [80%, 15%, 5%, 0%, 0%]}
    partner_inside_group: 0.9
    sorting: 0.3
    tendency_to_spend: {average: 0.5, spread: 0.1}
    owns: 90%
    close_to_the_edge: 5%
  group_2:
    people: {programmer: 20, clerk: 90, farmer: 60, plumber: 80, teacher: 40}
    not_looking: 130
    education: {average: 11, spread: 2}
    alone: 10%
    children: {couples: [5%, 10%, 20%, 25%, 40%], alone: [90%, 10%, 0%, 0%, 0%]}
    partner_inside_group: 0.95
    sorting: 0.2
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
  imports: {medicine: {bought_by: government, units: 20, price_abroad: 10, fixed: units}}
  exports: {software: {units: 10}, food: {units: 5}}
  reaction_to_price: 2
```

```yaml
# scenario.yaml
format: 1
drivers:
  ai:
    supply: {from: abroad, price_share: {low: 0.25, expected: 0.5, high: 0.75}, per_year: {low: -20%, expected: -5%, high: +10%}}
    effects:
      - {effect: less_work,  where: software, profession: programmer, size: 60%, start: 0, years: 2,  up_to: 100%}
      - {effect: less_work,  where: banking,  profession: clerk,      size: 60%, start: 1, years: 7,  up_to: 100%}
      - {effect: less_work,  where: food,     profession: farmer,     size: 30%, start: 3, years: 12, up_to: 70%}
      - {effect: less_work,  where: repairs,  profession: plumber,    size: 2%,  start: 3, years: 12, up_to: 100%}
      - {effect: new_skills, where: school,   profession: teacher, becomes: teacher_with_ai, do_not_manage: {low: 5%, expected: 15%, high: 30%}, start: 1, years: 6, up_to: 100%}
from_the_library: [{product: new_product_2, after_years: 3, share_of_extras: 10%, new_money: {low: 0, expected: 0.5, high: 1}}]
updated_professions:
  teacher_with_ai: {beginner_wage: as teacher, education: 15, skills: {study: 0.5, teaching: 0.7, software: 0.2}}
```

```yaml
# run.yaml
format: 1
months_before_the_change: 120
months_after_the_change: 240
seeds: {population: 30, events: 1}
settings: {quit_rate: 1.5%}                     # only those that differ from the spec, 1.14
options: {people_are_replaced: on, outside_world: on}
choices: [spending_lags, spending_keeps_up]     # always both (REQ-130)
read_after_years: [3, 10, 20]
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
- An unknown field, or a field written twice
- Trade without exports at the start; a reaction to price below 1.5
- A start in which the government has no debt

## 9. Second test, with the corrected rules

A throwaway program, not in the repo. **The corrected rules and these numbers were not reviewed.** The core economy with 1,000 people, who are replaced when they reach the end of working life. Half of what the government buys of X is exported instead, and the government imports for the same money, so trade is small. AI does half of the work of A in X, and is taken up over 5 years. 6 runs each; money balanced in every month. **Sizes mean nothing; no forecast.** Compared with no change, in both sets of choices (spec, REQ-130):

| Price of AI, as a share of the work it saves | Jobs, year 3 / 10 / 20, points: *spending lags* | The same: *spending keeps up* | What an average family can buy, year 10 / 20: lags | keeps up |
|---|---|---|---|---|
| 0, free | −5 / −3 / −2 | −3 / +2 / +2 | +24 / +27% | +29 / +40% |
| 0.25 | −6 / −3 / +1 | −3 / +1 / +3 | +2 / +4% | +12 / +22% |
| 0.5 | −7 / +2 / +2 | −5 / +2 / +2 | −5 / 0% | 0 / +7% |
| 0.75 | −7 / +3 / +2 | −7 / +1 / +1 | −2 / −1% | 0 / +2% |
| First 1.4, falls to 0.3 in 10 years | −2 / −3 / +2 | −2 / −1 / +2 | +1 / +7% | +7 / +16% |
| First 0.3, rises to 1.4 | −9 / 0 / +2 | −6 / +1 / +2 | −6 / 0% | −5 / +1% |

| Price 0.5, and | Jobs, year 10 / 20: lags | keeps up |
|---|---|---|
| a slow exchange rate (0.01) | −7 / +1 | −6 / +1 |
| a fast one (0.1) | +3 / +2 | +3 / +2 |
| AI makes X cheaper abroad too, by 15% | +3 / +3 | +2 / +2 |
| buyers abroad react twice as strongly (4) | +1 / +1 | +2 / +2 |
| imports of fixed money, not units | 0 / 0 | (always so) |

What it says, for this invented economy:

- **Fewer people have a job in year 3 in every row,** and families of A+A did worst. That is the part that holds.
- **Year 10 is undetermined** when AI has to be paid for: the speed of the exchange rate decides its sign.
- Jobs are back after 20 years in nearly all rows with paid AI. **This is arithmetic, not a finding:** who pays for imports must work for exports. Whether families live better is the question to ask, and it depends on the price of AI and on the set of choices.
- Free AI leaves fewer jobs when spending lags, and not when it keeps up.
- **Expensive AI hurts the poor:** when its price rises from 0.3 to 1.4, hardship among poor families was 16 and 12 points higher over ten years, because foreign money and with it imports became dearer.

**What the big review corrected here:** those who gain most join first, but were counted with the average gain; a saving stayed in the margin after AI was no longer used; AI was missing from a firm's costs; the price abroad stayed when AI makes things cheaper everywhere; the exchange rate could run away. The conclusion of the first test, "AI that has to be paid for brings jobs back", is withdrawn.

**Not tried:** population groups, public services, new skills at work, skills with years in the whole economy, the library, wants that move, several drivers together.

## 10. What is open

| # | Question |
|---|---|
| I2 | A start for an economy whose population already grows |
| I4 | What was not tried in section 9 |
| I5 | Lawyers without trainees: the model has no separate juniors (owner's decision), so a trainee is a profession of its own. A result about lawyers says so |

## 11. Numbers from a program *(later, with real data)*

**Owner:** both ways in, by hand and by a program; researched numbers enter by themselves; the weakest number gives way, and a number set by hand is never moved. *The form below is Claude's proposal. It was not tried.*

A program delivers **records**, one for each number:

```json
{
  "form": 1,
  "id": "2026-IL-0412",
  "about": "professions.teacher.education", "code": "ISCO-08 23",
  "kind": "cause",
  "measured": "INVENTED: median years of schooling of employed teachers",
  "value": 15, "low": 14, "high": 16, "unit": "years",
  "place": "Israel", "from": "2025-01", "to": "2025-12",
  "publisher": "INVENTED", "address": "INVENTED", "where": "table 3, row 2", "quote": "INVENTED",
  "found_by": "research agent, run 12", "found_on": "2027-01-02"
}
```

- **`about`** is the place in the description, the same path as in the files of section 6.
- **`kind`** is `cause` or `measured`. A cause goes into the description. A *measured result*, such as how much bread was sold or how many are unemployed, is never entered (section 7). It is kept to compare it with what comes out, and to make the start fit.
- **There is no field for strength.** The tool looks the number up at its address and decides itself: `official total`, `statistics`, `study` or `guess` (REQ-171). `By hand` can only be set by a person. Otherwise an agent could call its own invention an official total, and it would never move.
- Which record is used: REQ-173. The others stay visible.

**Making the numbers fit.** Researched one by one, they contradict each other: people bought 100 (a guess, 85 to 115), the bakeries sold 80 (a study, 78 to 88). Both become 85: the guess stops at its low.

0. First each number is checked: low ≤ value ≤ high, the unit, and the order of size (a total in thousands is found here).
1. Numbers set by hand and official totals stay.
2. The others move as little as possible, the weaker ones more, and none leaves its low and high.
3. If that is not enough, nothing is forced. The tool names the numbers that contradict each other, so that research returns to them, and the run does not start. The same when two numbers that may not move contradict each other.
4. The original stands beside the adjusted number, always.

Statistics offices do this with their own surveys and call it *balancing*. Step 2 is *weighted least squares with limits*: among all sets of numbers that fit, take the one with the smallest sum of squared moves, each divided by the size of the number and by its weakness. Weakness is 1 for `statistics`, 2 for a `study`, 4 for a `guess` *(ASSUMPTION)*. Before it, a check finds out whether any set fits at all, and if not, which total cannot be met.

Tried in a throwaway program, on invented tables of people by profession and industry, in which the truth was known:

| Table | Wrong before | Wrong after | Moved on average: statistics, study, guess | Time |
|---|---|---|---|---|
| 10 × 10 | 7.8% | 4.9% | 0.5%, 1.9%, 4.7% | below 0.1 s |
| 50 × 40 | 10.6% | 9.7% | 0.2%, 0.6%, 2.2% | 0.1 s |

**It makes numbers agree; it does not make them right.** In the larger table nearly all of the error stayed. For many more professions a solver for sparse tables is needed; that was not tried.


**What must add up** is a list, and it is not written yet *(before stage 2)*. Some are sums: people by profession = all who work. Some are products: jobs = work for one unit × units made. The method above solves sums. For products one side is fixed first, or they are solved in rounds; **this was not tried**. The start of the data model (5a) then corrects recipes and tax rates by one number each. Each of these numbers is shown, and one outside 0.9 to 1.1 (`ASSUMPTION`) stops the start, because it would change official numbers through the back door. A guess of 0 may move by its high, not by a part of 0.
