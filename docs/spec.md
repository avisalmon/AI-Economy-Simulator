# Simulator spec

> Status: **section 0 approved on 2027-01-01. Section 1 is a draft waiting for approval.** Nothing below is decided until it is written here and approved.
> Method: [methodology.md](methodology.md). Background: [deep research report](AI_Economy_Deep_Research_Report_HE.md),
> [research intent](AI_Economy_Model_Intent_HE.pdf). These are input to the spec, not decisions.

## 0. Intent of the solution

> **APPROVED by the owner on 2027-01-01.** Written from the owner's [intent document](AI_Economy_Model_Intent_HE.pdf), what he said in
> conversation, and the research report. Where the intent document and the conversation differ, the conversation wins because it is newer.
> Revised once: the first draft was about AI; the owner corrected it to changes in general.

### The question

**When something changes in a stable economy, how does the change spread through people, firms and prices, who gains and who loses, and where
does the economy settle?**

The change can be anything: an earthquake that destroys part of the production, a sudden rise or fall in demand for something, a new tax, or a technology
that needs fewer workers. **AI is the use case that started this project. It is not part of the model.**

### The idea

The same change does not hit everyone the same way. Two people in profession A lose the same job on the same day. One is young, with little
saved and a loan to repay. The other is experienced and owns assets that bring in income. For the first it is a crisis; for the second it may be
an inconvenience, or even a gain if prices fall. An average unemployment figure hides this completely.

It also does not stop with the person who was hit. People who earn less spend less. Firms then sell less, and change prices, profits, hiring
and investment. That reaches people who were far from the original change, and comes back again to those who were hit first.

So we build an economy **from the individual up**, and watch both levels at once: what happens to each person, and what it adds up to.

### What we are building

A simulator: a small artificial economy that runs step by step through time. The user defines it, lets it settle, changes something, and watches what follows.

1. **Define** professions, people and their attributes: income from work, savings, assets that bring in income, debts, expenses, age, experience,
   skills, and how able they are to change profession.
2. **Run it with no change** and see that the economy is stable. This is the baseline everything is compared with.
3. **Change something.** A change is described in general terms: what changes, for whom, by how much, when, how fast, and whether it is
   temporary or permanent. We call it a **change**, not a shock: a change can be slow, and a shock is simply a change that is sudden.
4. **Follow the reaction:** people look for work, retrain, cut spending, use savings, sell assets or fall into debt. Firms hire, dismiss, invest and
   change prices. Each reaction feeds the next step.
5. **Change an assumption and run again.** What matters is not one result but which conditions lead to which result.

### Abstract first

In stage 1 there are no real professions and no real data. There is profession A and profession B, each defined only by its attributes. This lets us
understand the mechanism itself before arguing about numbers, and change anything freely.

The simulator never knows what "profession A" stands for, and never knows **why** something changed. It only sees that demand for a product fell, or that
a profession's work now needs fewer hours. That is what makes the next steps possible: real data, for example from Israel, and real causes, such as
AI, are loaded into the same model instead of building a new one.

### Example changes

| Story outside the model | What the model sees |
|---|---|
| Earthquake | Part of the firms' means of production disappears at once; demand for building work jumps for a while |
| Fashion or taste | Demand moves from product X to product Y |
| AI | A profession's output needs fewer work hours, gradually and permanently; new kinds of work may appear |
| New tax or benefit | A payment between people, firms and government changes |

These are illustrations of the idea, not a list of requirements.

### What we do not assume

A change may destroy jobs, create them, or move them. Prices may fall because costs fall, or because people can no longer buy. Owners of assets may
gain from cheaper goods or lose when their assets lose value. Unemployment, prices, growth and inequality are **results of the run, never
settings**. For the AI use case the starting hypothesis is that work will **not** necessarily disappear; that too is only a hypothesis to test.

### What it is not

- **Not an AI model.** AI is one scenario among others.
- **Not a forecast.** It answers "what happens if", not "what will happen".
- **Not a list of professions at risk.** It is about the connection between the person and the economy.
- **Not a measure of people's worth.** A wage measures economic reward, not social value.
- **Not a website or a product at this stage.** It is a program that runs simulations.

### What makes it worth building

The research found good existing models for separate parts: some follow wealth, some follow moves between occupations, some follow prices, firms
and unemployment. It did not find one that joins all of these for the same people. That gap is our starting point. It is the finding of one survey, not proof
that nobody has done it.

### What must be true for us to trust it

Money is never created or lost without a defined mechanism: every payment leaves one side and reaches another. Without a change the economy
stays stable. Results are shown as ranges over repeated runs and different assumptions, not as one line.

### Interview

Answers marked *(intent document)* come from the PDF and were not yet confirmed for stage 1.

| # | Question | Answer |
|---|---|---|
| 1 | Who is it for, and what should they be able to do with it? | Partly answered. *What:* define abstract professions and people with attributes, and play with them in simulation (maybe mathematically later). *Who:* not answered yet |
| 2 | Which questions must it answer? | *(intent document)* Under what conditions automation changes the distribution of income, assets, opportunity and purchasing power, and how the economy adapts over time |
| 3 | What is it **not**? | *(intent document)* Not an economic forecast; not an average unemployment prediction or a list of professions at risk |
| 4 | Which economy: an invented small one, Israel, or any country? | In stages. First a fully abstract economy: profession A, profession B, with attributes such as number of people and experience; no real names and no real data. Then real data from a specific economy, for example Israel, placed on the same abstraction to play real scenarios |
| 5 | What time span and step: months, quarters, years? | A step of one month. Horizon 10-20 years *(intent document)* |
| 6 | What does a person see at the end of a run? | *(intent document)* Employment and unemployment by age and profession, moves between sectors, income and wealth by decile, consumption, output, prices, real purchasing power, poverty, inequality, profit share, government revenue. Which of these belong in stage 1 is open |
| 7 | How will we know that it works? | *(intent document)* Consistent accounting, a stable run without a change, sensitivity tests. Fit to real data belongs to stage 2 |

### Stages

| Stage | What it is | Status |
|---|---|---|
| 1. Abstract model | Professions, people and their attributes are defined by the user. No real names, no real data. Simulation first | Being specified now |
| 2. Real-life model | Data from a specific economy, for example Israel, fills the same abstraction | Later |
| 3. Beyond | Open. A mathematical treatment is one possibility the owner mentioned | Not defined |

## 1. Full spec

> **DRAFT, waiting for the owner's approval.** Built on the approved [data model](data_model.md), which defines every element and field; they are not repeated here.
>
> **About the formulas.** They are deliberately simple and all are `ASSUMPTION`: reasonable first rules of a kind used in agent-based models, not yet checked
> against a source. Each has a number that can be changed. Capital letters in `<...>` are settings.

### 1.1 Using the simulator

| ID | Requirement |
|---|---|
| REQ-1 | The user describes an economy in a text file: professions, products, firms, population, rules and settings. No change to the program is needed |
| REQ-2 | The user describes changes in a separate file, so the same economy can meet different changes |
| REQ-3 | A run takes an economy, zero or more changes, a number of months and a seed, and produces results |
| REQ-4 | A run with a change is always compared with the same run without it, using the same seed |
| REQ-5 | Options can be switched off one by one: caution, passing of time for people, outside world, the central bank's rule, compulsory service |
| REQ-6 | A wrong description is refused before the run starts, with a message saying what and where: shares that do not add up, an unknown profession, a need that no product serves |
| REQ-7 | Every setting has a name, unit, value, allowed range and source, or is marked `ASSUMPTION` |

### 1.2 Creating the starting economy

| ID | Requirement |
|---|---|
| REQ-10 | Create the people and households from the population description, using the matching table. The number of people in each profession comes out as requested |
| REQ-11 | Draw personal numbers (spending, caution, learning ability) from distributions the user gives |
| REQ-12 | Divide shares in firms between households by one concentration setting, from equal to very concentrated |
| REQ-13 | Find the start: first solve the average economy on paper (one page of equations in which nothing changes), spread it over the people, then let it run. **Settled** means the limits of REQ-74 hold for 24 months in a row, within 600 months; otherwise stop and name what drifts |
| REQ-14 | Give each person a learning ability and an education. By default they are independent of family and wealth; links are settings |

### 1.3 Households

| ID | Requirement | Rule |
|---|---|---|
| REQ-20 | Income goes to the household's wallet | Sum over adults of wages after tax and pension, plus welfare, pensions, rent and dividends |
| REQ-21 | Spending | `needs + tendency * (income - needs) + use_of_savings * savings` when income covers needs; otherwise `max(needs, income + use_of_savings * savings)`, as far as savings reach. Income includes last month's dividends |
| REQ-22 | Caution, optional | The part above needs is multiplied by `max(0, 1 - caution * worry)` |
| REQ-23 | Short of money | Follows the list of steps in the settings (data model, section 5) |
| REQ-24 | Choosing products | For each product: the need, `necessity * normal amount` in units, is bought first. What is left buys extras in the proportions `(1 - necessity) * normal amount * (price / first price)^(-<reaction to price>)`, in units. Extras may go above the normal amount |
| REQ-26 | Necessity scale | Every product has a necessity from 0 (luxury) to 1 (necessity). When even the needs cannot be paid, the least necessary is given up first |
| REQ-28 | Loans in the budget | Interest and repayment are due every month, after needs and before extras. A missed payment is recorded, and after `<MONTHS>` of them the loan is treated as unpaid |
| REQ-29 | A child's education | Grows with age and with what the household and the government spend on it |
| REQ-27 | Needs are quantities | The cost of needs is calculated at this month's prices, so a more expensive necessity raises it |
| REQ-25 | Hardship is counted | A household is in hardship in any month in which its needs are not covered |

### 1.4 Work

| ID | Requirement | Rule |
|---|---|---|
| REQ-30 | How much work is needed | The production that is really possible (plan, machines, materials) × hours per unit for each profession, counted as beginner hours. People cover it according to their level (REQ-38) |
| REQ-31 | Fewer or more jobs | The firm moves towards the hours it needs, by at most `<MAX SHARE>` a month and at least one person. Working hours stay full: it dismisses, it does not cut everybody's hours. First it does not replace people who leave. Then it dismisses at random, without regard to experience. New capacity has no limit on hiring |
| REQ-37 | Normal movement | Every month a share `<QUIT RATE>` leave their job, also in calm times, and an application succeeds with a chance below 1 |
| REQ-38 | Experience | At the start, experience is spread evenly from 0 to a full working life in every profession. `level = 1 + min(1, experience in this profession / working life)`. Wage = going wage × level, and work done = level. A new profession starts at level 1, and coming back to an old one keeps its experience |
| REQ-32 | Applying | A person looking for work applies to jobs in professions they can do, better paid first. When there are not enough jobs, the order is drawn at random, without regard to experience |
| REQ-33 | Deciding to retrain | After `<PATIENCE>` months without work, a person compares: `chance of a job * new wage at level 1, rising with experience * months left to work` against staying and the cost. `chance = min(1, open jobs / (seekers + people already training for it))`. They go only if the other income and savings cover needs until the end. Partners do not start in the same month |
| REQ-34 | Cost of a move | From the movement table, or from missing skills: `time = <MONTHS PER SKILL> * missing skill / adaptability`. Adaptability comes from learning ability, education and age |
| REQ-35 | Wages | For each profession: `change = <SPEED> * (open jobs per seeker - normal)`, within limits. The same speed up and down, as tested; slower downwards is a setting. Normal is taken from the settled economy. Everyone in a job follows the going wage |
| REQ-36 | Nobody works more than full time, and nobody has two full jobs | |

### 1.5 Firms

| ID | Requirement | Rule |
|---|---|---|
| REQ-40 | Expected demand | `expected = expected + <SPEED> * (last month's demand - expected)`. Demand includes what people wanted and could not get |
| REQ-41 | Production | Plan = expected demand + `<SHARE>` of (wanted stock − stock). Actual = the smallest of: plan, what the workers can make, what the machines can make, what the materials allow, added over the recipes in use |
| REQ-42 | Price | A result, never set except for its first value. `price = last price + <COMPETITION> * (cost per unit * (1 + normal margin) - last price)`, then a small step by how far stock is from the wanted stock; no step when they are close. Cost per unit = wages + materials + wear of machines. Never below cost for more than `<MONTHS>` |
| REQ-47 | Competition: how fast a change in cost reaches the price | One number per industry. Near 0 the firm keeps a saving for years; near 1 buyers get it within a month. It must be above 0: at 0 the test economy collapsed |
| REQ-43 | Investment | Replaces machines that wear out; rebuilds machines that were destroyed when the demand is still there; adds machines when they are nearly fully used for `<MONTHS>` |
| REQ-44 | Profit | Defined in the data model, section 5. After tax and loan payments `<SHARE>` is paid to the owners, and also whatever cash is above a buffer of `<MONTHS>` of costs |
| REQ-45 | New capacity and new products | After `<MONTHS>` of profit above `<LEVEL>`, or of unmet demand above `<LEVEL>`, the industry grows. A product nobody makes yet can start when people want it. Paid for by households with spare money, and by the bank |
| REQ-46 | Shrinking | An industry that cannot pay, even with a loan, closes the part it cannot carry; that part is divided as in the data model, section 7 |
| REQ-48 | New technology | A new recipe, used automatically along a curve, or only if the firm finds it cheaper; the user chooses. The old recipe goes on until the new one has people |

### 1.6 Bank, government, pension fund, central bank, outside world

| ID | Requirement | Rule |
|---|---|---|
| REQ-50 | Loans | Asked for before wages are due. Given if the borrower's payments stay below `<SHARE>` of income, and the bank's own capital stays above `<SHARE>` of its loans |
| REQ-51 | Unpaid loans | The bank takes the loss from its own capital |
| REQ-52 | Taxes | Four rates: wages, profits, purchases, income from assets |
| REQ-53 | Welfare | A list of general rules: condition, amount, duration |
| REQ-54 | Government debt | Taxes move a little up when debt is above the goal and a little down when it is below, never by more than `<STEP>` a month. The goal is a fixed amount of money, and is the anchor of the price level |
| REQ-55 | Pension fund | Takes contributions, holds shares and deposits, and pays retired people |
| REQ-56 | Interest rate | Fixed, or by the central bank's rule if that option is on |
| REQ-57 | Outside world, optional | Buys more of our products when they are cheaper than abroad; sells at its own prices; may own shares |

### 1.7 The change

| ID | Requirement |
|---|---|
| REQ-60 | A change has: what, for whom, how much, start, speed, and whether it lasts. "For whom" can be all, an industry or a profession |
| REQ-61 | A change can touch only a cause. Trying to change a result, such as unemployment, is refused |
| REQ-62 | Several changes can run together |
| REQ-63 | A future profession can be in the economy from the beginning with no demand, and become needed through a change |

### 1.7a What influences what

Three kinds of numbers:

| Kind | Examples | Who sets it |
|---|---|---|
| Cause | Recipes, necessity, normal amounts, government purchases, orders and prices from outside, tax rates, moving costs, competition | The user; a change may touch it |
| Starting value | First prices and wages, savings, who owns the firms | The user or the setup; afterwards only the model |
| Result | Prices, wages, jobs, income, spending, profit, unemployment, inequality | Only the model |

Foreign prices are the exception: they are a price, but set from outside.

```mermaid
flowchart TD
    Jobs[Jobs and wages] --> Income[Household income]
    Income --> Spending[Spending: needs, then extras]
    Spending --> Sales[Sales: shortage or leftover]
    Sales --> Production[Production plan]
    Production --> Jobs
    Sales --> Price[Product price]
    Jobs -->|cost, by competition| Price
    Price --> Spending
    Sales --> Profit
    Price --> Profit
    Profit -->|dividends| Income
    Profit -->|new capacity| Production
```

| Loop | How it goes round | Effect |
|---|---|---|
| Spending | Fewer jobs, less income, less spending, fewer sales, fewer jobs | Makes a change bigger |
| Price | Fewer sales, goods left over, lower price, people can buy more | Calms it down |
| Cost | Cheaper to make, lower price if it is passed on, people buy more, more production | Calms it down; depends on competition |
| Profit | Higher profit, then either richer owners or new capacity that hires | Either way |
| Education, slow | A poor household spends less on its children, they can enter fewer professions, and earn less | Makes a change last into the next generation |
| Moving | Jobs lost in one profession, people retrain, shortage elsewhere is filled | Calms it down, slowly |
| Worry, optional | Jobs lost nearby, people spend less before anything happened to them | Makes a change bigger |

Whether the economy settles depends on which loops are stronger. This is why the same change can end well or badly.

### 1.8 What must always be true

| ID | Requirement |
|---|---|
| REQ-70 | **Money balances** every month, to the smallest unit. If not, the run stops and says where |
| REQ-71 | **Things balance** every month: goods, homes, machines, hours and people |
| REQ-72 | The same description and seed give exactly the same result. Each random draw depends on seed, month, person and purpose, so a change does not reshuffle the luck of others |
| REQ-73 | A change of size zero gives exactly the run without a change |
| REQ-74 | **Stability:** with no change, for 240 months after settling and for each of 30 seeds, unemployment stays within 1 percentage point, and the yearly averages of the price level, production, and debt and savings compared with income stay within 2% of the first year. The level itself must also be acceptable, for example unemployment below 10% (all `ASSUMPTION`) |
| REQ-75 | **Return:** after demand falls by 10% for 3 months, every main measure is within 2% of the run without the change after at most 60 months. If not, this is reported as a result (`ASSUMPTION`) |
| REQ-76 | The three families of the walkthrough exist as a ready example. It fixes prices, wages and working hours as the walkthrough did, and gives its numbers to one decimal. With the normal rules it gives different numbers |

**How balance and stability are reached.** They are two different problems (discussed with the owner).

- **Balance is not searched for; it is built in.** Every payment is written on both sides in the ledger, so it balances by construction, like the current at a
  node of a circuit.
- **Stability has no formula, so it is found by trying.** First we look for the operating point: run the model again and again with no change until the flows stop
  moving. Then we test it: run on, and give it a small push.
- **If it drifts,** a search may adjust a few chosen settings, such as the speed of the price rule, to make the drift smallest. It may adjust only settings the
  user allowed, never turn a rule off, must also keep the return after a push, and it reports what it changed. Otherwise it could hide a mistake in the model by bending the numbers.

### 1.9 Results

| ID | Requirement |
|---|---|
| REQ-80 | For the whole economy, every month: unemployment, people in retraining, production, prices, wages, profits, taxes, government debt |
| REQ-81 | For people: income, wealth and hardship, by profession, by age, by wealth group, and by the mix of professions in the household |
| REQ-82 | Inequality of income and of wealth |
| REQ-83 | Follow chosen households month by month, as in the walkthrough, to tell their story |
| REQ-84 | Real purchasing power: what the income can buy, not only its amount |
| REQ-85 | Save the results with the description, settings, seed and program version that made them |
| REQ-86 | **"Ends well" is defined before the run**, by the user. The default (proposed): 120 months after the change begins, hardship is not higher than in the run without it, unemployment is within 1 point of it, and the poorest fifth can buy at least as much |

### 1.10 Trusting a conclusion

The model has many settings, so almost any result can be produced by choosing them. This chapter exists for that reason.

| ID | Requirement |
|---|---|
| REQ-90 | Every result is a range over many seeds |
| REQ-91 | A sensitivity run changes the settings within their ranges and shows which ones move the result most |
| REQ-92 | A conclusion is a sentence written **before** the runs, for example "homes with A + A suffer more than homes with A + B". It is reported with how often it holds, in what share of the tested settings, and with how many settings were rejected because the economy did not settle |
| REQ-93 | Three settings are always examined: how easily capacity grows, how concentrated ownership is, and the government's debt goal |
| REQ-94 | The user writes what they expect before a run, so that a surprise can be recognised |
| REQ-99 | Each loop of 1.7a can be switched off, to see which one causes a result |

### 1.10a A suggested order, not decided

Everything above stays in the model. Six of the ten reviewers suggested leaving some of it for later: buying and selling homes and shares, the outside world, the central bank's rule, and compulsory service. Each
can be added after the core is stable. The owner has asked to finish the elements first, so this is only noted here.

### 1.11 Not in stage 1

Real professions, real data and any forecast. Also left out, with what it may distort: several banks (no competition or chain of bank failures),
separations and remarriage, regions and commuting, work without pay, working part time by choice, and people leaving or entering the country.

### 1.12 Technology

**Decided:** our own model, written in Python. The rest of this chapter is **proposed**.

| Part | Choice | Why |
|---|---|---|
| Language | Python 3.12 or newer, with type hints | Owner's choice; quick to change while we are still learning what the model should be |
| Structure | Object-oriented: a class for each element of the data model, in small modules | The code reads like the data model |
| Describing an economy and a change | YAML text files | Easy to read and edit by hand, and to compare in git |
| Checking the descriptions | pydantic | Refuses a wrong file with a clear message (REQ-6) |
| Random numbers | A separate stream for each person and purpose, made from the seed | Same seed, same result, and a fair comparison (REQ-72) |
| Money | **Whole numbers** of a very small unit, for example 1/10,000, never decimals; goods in the same way | Decimal fractions in a computer are rounded, so sums drift. Whole numbers make the balance check exact (REQ-70) |
| Results | Tables with pandas, saved as CSV, with the run's description beside them | Opens anywhere (REQ-85) |
| Charts | Plotly on the screen, matplotlib for saved pictures; in a separate module | The model never depends on it (REQ-95) |
| Running | A command in the terminal: economy file, change file, months, seed | Simple to repeat and automate |
| Screen | Streamlit, in a separate module; see 1.13 (**decided**) | All in Python, little code, good for changing and comparing |
| Many runs | Separate processes, one per run | Uses all the cores of the computer; runs do not affect each other (REQ-90, REQ-91) |
| Tests and style | pytest and ruff | Already in `requirements-dev.txt` |
| Environment | `env/` stays local; `requirements.txt` is in git | The project's method. A package is added only in the sprint that first needs it |

**Two design rules**

1. **The ledger.** There is one class that moves money, and nobody else may touch a wallet. Every entry has two or more sides that add up to zero, and a
   reason; this also covers loans, losses and changes in value. Then money cannot appear or vanish by mistake, and we can always ask where it went. Goods have the same kind of ledger.
2. **Behaviour is replaceable.** How a household spends or a firm sets its price is a separate piece that can be exchanged for another, because these are
   exactly the rules we are least sure of.

**How the code is divided**

| Module | Holds |
|---|---|
| `elements` | Person, household, profession, product, firm, bank, government and the others |
| `ledger` | Movement of money and goods, and the balance check |
| `behaviour` | The replaceable decision rules |
| `markets` | Jobs, goods, loans, homes and shares: who meets whom, and at what price |
| `changes` | The change, and the list of causes it may touch |
| `engine` | The order of events in a month |
| `setup` | Reading the files, creating the people, finding the balanced start |
| `results` and `charts` | Recording, comparing and drawing |
| `screen` | The Streamlit screen; uses the others, and nothing uses it |

**Not used, on purpose:** a database, or a public web site. The screen (1.13) is a thin layer; the simulation runs without it.
Agent-modelling frameworks such as Mesa are also not used at first: our order of events is our own, and the part such a framework would save is small.
Speed comes second to clarity; if a run is too slow, we measure first and then speed up only the slow part.

| ID | Requirement |
|---|---|
| REQ-95 | The simulation runs without any screen or chart; showing results is separate |
| REQ-96 | 1,000 households over 240 months run in about a minute on an ordinary computer (`ASSUMPTION`), because conclusions need many runs |
| REQ-97 | Money moves only through the ledger, in whole units. When an amount does not divide evenly, a fixed rule says who gets the remainder |
| REQ-98 | A behaviour rule can be exchanged by a setting, without changing the engine |

### 1.13 User experience

**Decided:** the engine is a pure Python library with a terminal command, and a thin screen sits on top of it. The screen is built with **Streamlit**: it is written in
Python, opens in the browser on the user's own computer, and gives sliders, charts and tables. If the simulator ever becomes a public teaching tool, a JavaScript
front end can replace the screen and use the same engine. The content of the screens below is **proposed**.

**The basic loop:** change a setting, run, compare. Everything on the screen serves this loop.

| Screen | The question it answers | What is on it |
|---|---|---|
| 1. Economy | What world am I looking at? | Choose or edit an economy: professions, products, firms, households, rules. A short summary: how many people, who works where, who owns what |
| 2. Balance | Is this world stable before I touch it? | The run with no change. A clear yes or no, and what drifts if the answer is no |
| 3. Change | What happens to it? | Build a change from its parts: what, for whom, how much, when, how fast, whether it lasts |
| 4. Result | What did the change do? | With and without the change on the same chart: unemployment, prices, production, inequality |
| 5. People | Who won and who lost? | By profession, age, wealth and type of household. Choose one family and follow it month by month |
| 6. Trust | Can I believe this? | Many runs with different seeds and settings: the range, how often the conclusion holds, and which settings move it most |

#### Feeding the data

**Proposed.** The model has hundreds of numbers, and nobody should have to type them. So the user starts from something that works and goes deeper only where
it matters.

| Level | What the user does | Example |
|---|---|---|
| 1. Pick | Chooses a ready economy that is already stable | "Small economy: 3 professions, 2 products" |
| 2. Dials | Moves a few dials, each of which sets many numbers | How concentrated ownership is; how often partners share a profession; how easily people change profession |
| 3. Tables | Edits lists like in a spreadsheet | One row per profession, one per product |
| 4. Files | Edits the text file | Everything |

How each kind of data is fed:

| Data | Best way | Why |
|---|---|---|
| Professions, products, firms | An editable table, with totals that are checked while typing | They are lists |
| Personal numbers, such as tendency to spend | Average and spread, with the resulting curve drawn at once | The user thinks about a population, not about 1,000 people |
| Movement table | A colored grid, filled from the skills; any cell can be changed by hand, and changed cells are marked | 10 professions have 90 cells; a grid shows at a glance who can go where |
| Who lives with whom | One dial, with the full table behind it | See the matching table in the data model |
| The change | **A sentence with blanks**, and a small curve that shows it over time | It reads as what it means |

The sentence of a change: *"Starting in month **24**, over **60** months, product **X** needs **40%** fewer hours of profession **A**, **permanently**."*

Each number shows its unit, its allowed range, and whether it is an assumption. A mistake is shown beside the field, in words, and not only when running.
Undo and "back to the original" are always available.

#### Presenting the results

**Proposed.** From the whole to the person, and back.

| Step | View | What it shows |
|---|---|---|
| 1 | **Headline** | Two or three sentences in plain words: what changed, who was hurt most, whether the economy settled |
| 2 | **Two lines** | Each main measure with the change and without it. The space between the lines **is** the effect, so it is colored |
| 3 | **The crowd** | Every household is one dot, colored by its state: fine, living on savings, in debt, in hardship. Dots are grouped by the professions in the home. A slider moves through the months, and one sees the trouble spread |
| 4 | **Moves between professions** | A flow picture: from which profession people left, where they arrived, and who got stuck |
| 5 | **One family** | Click a dot: its story month by month, like the walkthrough, with the events marked: lost a job, savings ran out, started retraining |
| 6 | **Where the money went** | A map of the economy with arrows between households, firms, bank and government; the thickness is the amount. Comparing two months shows where the flow was cut |
| 7 | **How sure** | The line becomes a band: the range over many runs |

The crowd is the heart of the screen, because it shows both levels of the model at once: each person, and what they add up to. A mark has a shape and a color for its state.

- At most three charts at once; the rest is one click away.
- The same color means the same thing everywhere, and a state is never shown by color alone.
- Charts on the screen can be pointed at and clicked, so they are drawn with Plotly. matplotlib stays for saved pictures.
- Every chart can be saved as a picture, and its numbers as a table.

#### What it looks like, and how it feels to understand a result

**Proposed.** These are drawings, not output of a simulator, which does not exist yet. Pictures 1, 2, 3, 5 and 7 tell one invented story; 4 and 6 show another change, the one in the walkthrough. All numbers are invented, except in pictures 4 and 6, where
they come from the [walkthrough](walkthrough.md). They show the form of an answer, not an answer.

The feeling we want is of an investigation: each picture answers one question and raises the next one.

**"I wonder what happens if…"** You complete a sentence, and see at once what you have asked for.

![A sentence with blanks describing a change, and a curve of the change over time](images/ux-1-change.png)

**"So what did it do?"** You see the gap open. Here unemployment doubles and then comes most of the way back, production falls and then ends higher, and prices fall (in this
drawing; whether they do depends on competition, REQ-47). It
looks almost like good news. But one line stays far from where it was: hardship.

![Four measures with and without the change](images/ux-2-effect.png)

**"Who are these people?"** You go to the crowd and move through the months. The trouble starts in homes with profession A. In homes with two of them it turns
red. Later a few marks change color in homes that have nothing to do with A. That is the change spreading, and you can see it happen.

![Three hundred households as marks, colored by their state, in three different months](images/ux-3-crowd.png)

**"What happened to this one?"** You click one mark, and it becomes a family. Both lose their jobs, six months of savings, and then the needs are not covered. A
percentage has become a story.

![One family's income, spending and savings month by month](images/ux-4-family.png)

**"Why didn't they just move to another profession?"** Some did. You see where they went, and who is still looking: almost all from A.

![Flows of people between professions](images/ux-5-moves.png)

**"But if production is the same, where did the money go?"** Wages were cut in half, and a new arrow appeared: profit to the owners. Spending did not change, but
it is other people who spend.

![Money flows between households, firm and government before and after](images/ux-6-money.png)

**"Is it always like this?"** The last and most important picture. This is no longer one story but a map of conditions: where firms open easily and ownership is
spread, it ends well; in the opposite corner it does not. Beside it, how often each conclusion holds.

![A grid of hardship by ownership and ease of opening firms, and how often conclusions hold](images/ux-7-conditions.png)

**What the user should be able to say at the end:** not "AI causes unemployment", but *"in this economy, a change like this hurts mostly homes where both work in the same
profession; whether it ends well depends on how easily firms open and on who owns them; and this held in most of the settings I tried."*

#### Rules for the screen

- **Every number is beside the same number without the change.** A number alone says little.
- **Assumptions are visible.** Settings marked `ASSUMPTION` look different, and a result says which ones it rests on.
- **A result is never shown as a forecast.** The wording is "in this economy, with these settings".
- **Families have stories, not only averages.** From any chart one can reach the households behind it.
- **A run starts when the user asks,** not at every movement of a slider, because a run takes time. Progress is shown, and a run can be stopped.
- **Economic terms are explained** where they appear, in one sentence.

**Three ways to use the same engine**

| Way | Good for |
|---|---|
| Screen | Playing, exploring, showing to others |
| Terminal command | Repeating exactly, and running many |
| Notebook | Digging into one run with one's own analysis; optional |

| ID | Requirement |
|---|---|
| REQ-100 | The screen contains no economic logic. Everything it does can also be done from the terminal, with the same result |
| REQ-101 | A change can be defined, run and compared with the run without it, entirely from the screen |
| REQ-102 | What was set on the screen can be saved as the same text files the terminal uses, and opened again |
| REQ-103 | A single household can be followed month by month: income, spending, savings, debts, jobs |
| REQ-104 | A run that fails the balance check, or an economy that is not stable, is shown clearly and its results are not presented as valid |
| REQ-106 | A new user can pick a ready economy, add a change and see the result without typing a number that is not part of the change |
| REQ-107 | Each ready economy has passed the balance and stability checks |
| REQ-108 | A change is shown as a sentence and as a curve before it is run |
| REQ-109 | The crowd view shows every household in any month, and a click opens its story |
| REQ-105 | Two or more runs can be compared side by side, for example equal and concentrated ownership |

## 2. Open questions

| # | Question | Status |
|---|---|---|
| Q1 | Build our own Python model, or extend BeforeIT (Julia, Bank of Italy)? | ANSWERED: our own, in Python |
| Q2 | Is the basic unit a person or a household? | ANSWERED: both. See the decisions log |
| Q3 | Time step: a month or a year? | ANSWERED: a month |
| Q4 | Which parts of the economy are in the first version? The intent document lists government, banks, credit, taxes and transfers, with foreign trade later. Settled so far: a government that pays child allowances, and firms. Discussed and drafted, not confirmed: one bank, and a central bank as a policy rule | OPEN |
| Q5 | Who will use it: the owner alone, students, or others? | OPEN |

## 3. Decisions log

| Date | Decision | Why |
|---|---|---|
| 2027-01-01 | Experience is spread evenly in every profession, and juniors are not a separate problem in the model. Dismissal is at random; a change cannot aim at a range of experience | Owner's decision |
| 2027-01-01 | Experience is a linear scale: a senior costs twice as much as a beginner and is worth twice as much (M27). Replaces the proposal of separate junior and senior work | Owner's decision |
| 2027-01-01 | One firm stands for a whole industry. Competition becomes a number per industry; a "new firm" becomes new capacity or a new product | Owner: each firm represents the whole |
| 2027-01-01 | Intelligence and education are in the model. Intelligence is called *learning ability* and does only that; education is built up and can be paid for | Owner asked for both; the form is Claude's proposal |
| 2027-01-01 | A new technology is a new recipe, adopted automatically or by the firm's own choice | Claude's proposal to support both; the owner answered "good" |
| 2027-01-01 | The rules were revised after ten reviews: normal movement, resting point, price anchor, financing before wages, separate luck for each person | [Reviews](reviews.md); owner asked to add what Claude agrees with |
| 2027-01-01 | Products stand on a scale from necessity to luxury. This changes the approved data model: necessity replaces "extra", "can be cut" and "reaction to income" | Owner: bread is not like wine or a vacation |
| 2027-01-01 | Prices are a result. A setting says how much of a change in cost reaches the price, and it rises with competition | Gap found by the owner's question; the addition was agreed by the owner |
| 2027-01-01 | A thin screen in Streamlit on top of a pure Python engine with a terminal command. No Electron and no desktop GUI; JavaScript only if it becomes a public tool | Recommended by Claude, agreed by the owner |
| 2027-01-01 | The full spec stays a draft. Each chapter is discussed before approval, and the backlog waits | Owner: "we have a long way to go before the backlog" |
| 2027-01-01 | Our own model in Python, not an extension of BeforeIT | Recommended by Claude, agreed by the owner: according to our research BeforeIT has no professions and no individual household wealth, which are the heart of this model |
| 2027-01-01 | **Section 0 (intent) and the data model are approved.** Items marked provisional or proposed are approved as a starting point, and are still to be checked while building | Owner: "I approve it" |
| 2027-01-01 | Agreed: time passes for people (with a switch); ownership of firms at the start is one dial; new firms open after months of high profit or unmet demand; the cost of retraining is divided by a setting | Proposed by Claude, agreed by the owner (M1, M12, M16, M17) |
| 2027-01-01 | What a household does when money runs out is provisional and adjustable; it must always balance | Owner: looks right but not sure; we will figure it out as we build |
| 2027-01-01 | One step is one month | Proposed by Claude, confirmed by the owner: savings can run out within months, and a yearly step would hide it |
| 2027-01-01 | A household can own four kinds of assets: its home, a rental home, shares, and a pension | Proposed by Claude, confirmed by the owner |
| 2027-01-01 | The model must pass two separate checks: balance (exact, every period) and stability (no change means it settles) | Owner: we must be able to calculate and stabilize it, with all the connections balanced |
| 2027-01-01 | A product is described by what it takes to make a unit, and by how people want it | Claude's proposal, accepted by the owner |
| 2027-01-01 | Unknown future professions are ordinary professions with abstract names and abstract moving costs | Owner: it does not change the model, and we do not need to know what they are |
| 2027-01-01 | Define the elements of the model first. How to start and what to simplify is discussed later | Owner |
| 2027-01-01 | Changing profession costs time and money, in a two-dimensional table from profession to profession, and also depends on the person | Owner: an engineer moves easily to another engineering profession, but not to a medical one |
| 2027-01-01 | Demand for work comes from firms, including newly established ones | Owner |
| 2027-01-01 | Firms are modelled completely, with their own assets and members | Owner: needed for the full picture |
| 2027-01-01 | The household part of the model is enough for now | Owner |
| 2027-01-01 | Households can react to risk before a job is lost (caution). It is an option that can be switched on or off | Owner: "something that we can use or not, but we can model it" |
| 2027-01-01 | Each household has a spending profile, separate from its needs and drawn at random | Owner: needs are the same for everybody, but some households tend to spend more and some less |
| 2027-01-01 | The population is created with statistics for which professions live together in one household | Owner: two people in high tech are affected differently from one in high tech and a physician, or from two social workers |
| 2027-01-01 | The mix of professions in a household affects how the household behaves, not only its income | Owner: a stable profession beside a sensitive one may change the household's behaviour |
| 2027-01-01 | Keep every element as general as possible. The cost of a child is a general model of how much money is needed to support them, for example for education, not a fixed rule | Owner's decision |
| 2027-01-01 | Both levels exist: individuals with their own profession and job, inside a household that shares property, savings and debts | Owner: partners are affected differently, but one can support the other; a couple who are both hit is a different case |
| 2027-01-01 | Children are in the model. They have no work and no wealth, they cost money, and they count for child allowances | Owner: the economy has to pay for them |
| 2027-01-01 | The term is **change**, not shock. Speed is an attribute of a change: from slow to sudden (a shock) | Owner's decision |
| 2027-01-01 | The model is about **changes** in a stable economy, whatever their cause. AI is only a use case and does not appear in the model | Owner's correction of the first draft of section 0 |
| 2027-01-01 | Work only on the spec for now; no simulator code | Owner's decision |
| 2027-01-01 | Build in stages: abstract model first, then a real-life model on the same abstraction | Owner's decision |
| 2027-01-01 | Stage 1 has no real profession names and no real data | Owner: it is about defining professions and people and playing with them |
| 2027-01-01 | Simulation first; mathematical analysis maybe later | Owner's decision |
| 2027-01-01 | Use the FullStackBKM development method, adapted for a Python simulator | Owner's own proven method |
