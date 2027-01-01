# Simulator spec

> Status: **section 0 is a draft waiting for approval; interview in progress.** Nothing below is decided until it is written here and approved.
> Method: [methodology.md](methodology.md). Background: [deep research report](AI_Economy_Deep_Research_Report_HE.md),
> [research intent](AI_Economy_Model_Intent_HE.pdf). These are input to the spec, not decisions.

## 0. Intent of the solution

> **DRAFT, waiting for the owner's approval.** Written from the owner's [intent document](AI_Economy_Model_Intent_HE.pdf), what he said in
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

_(Written only after [data_model.md](data_model.md) is approved. High-level chapters, with requirement IDs: `REQ-1`, `REQ-2`, ...)_

## 2. Open questions

| # | Question | Status |
|---|---|---|
| Q1 | Build our own Python model, or extend BeforeIT (Julia, Bank of Italy)? The owner said "probably a Python script"; not yet decided | OPEN |
| Q2 | Is the basic unit a person or a household? | ANSWERED: both. See the decisions log |
| Q3 | Time step: a month or a year? | ANSWERED: a month |
| Q4 | Which parts of the economy are in the first version? The intent document lists government, banks, credit, taxes and transfers, with foreign trade later. Settled so far: a government that pays child allowances, and firms. Discussed and drafted, not confirmed: one bank, and a central bank as a policy rule | OPEN |
| Q5 | Who will use it: the owner alone, students, or others? | OPEN |

## 3. Decisions log

| Date | Decision | Why |
|---|---|---|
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
