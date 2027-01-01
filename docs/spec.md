# Simulator spec

> Status: **section 0 is a draft waiting for approval; interview in progress.** Nothing below is decided until it is written here and approved.
> Method: [methodology.md](methodology.md). Background: [deep research report](AI_Economy_Deep_Research_Report_HE.md),
> [research intent](AI_Economy_Model_Intent_HE.pdf). These are input to the spec, not decisions.

## 0. Intent of the solution

> **DRAFT, waiting for the owner's approval.** Written from the owner's [intent document](AI_Economy_Model_Intent_HE.pdf), what he said in
> conversation, and the research report. Where the intent document and the conversation differ, the conversation wins because it is newer.

### The question

**When AI changes how much human work each profession needs, under what conditions do income, wealth, opportunity and purchasing power
shift, and how does the whole economy adjust over time?**

### The idea

The same shock does not hit everyone the same way. Two people in profession A lose the same job on the same day. One is young, with little
saved and a loan to repay. The other is experienced and owns assets that bring in income. For the first it is a crisis; for the second it may be
an inconvenience, or even a gain if prices fall. An average unemployment figure hides this completely.

It also does not stop with the person who was hit. People who earn less spend less. Firms then sell less, and change prices, profits, hiring
and investment. That reaches people who were never exposed to AI at all, and comes back again to those who were.

So we build an economy **from the individual up**, and watch both levels at once: what happens to each person, and what it adds up to.

### What we are building

A simulator: a small artificial economy that runs step by step through time. The user defines it, introduces an AI shock, and watches what follows.

1. **Define** professions, people and their attributes: income from work, savings, assets that bring in income, debts, expenses, age, experience,
   skills, and how able they are to change profession.
2. **Run it without AI** and see that the economy is stable. This is the baseline everything is compared with.
3. **Introduce a shock:** how much of a profession's work AI can do, how fast it is adopted, how much it raises productivity, and whether
   new work is created.
4. **Follow the reaction:** people look for work, retrain, cut spending, use savings, sell assets or fall into debt. Firms hire, dismiss, invest and
   change prices. Each reaction feeds the next step.
5. **Change an assumption and run again.** What matters is not one result but which conditions lead to which result.

### Abstract first

In stage 1 there are no real professions and no real data. There is profession A and profession B, each defined only by its attributes. This lets us
understand the mechanism itself before arguing about numbers, and change anything freely.

The simulator never knows what "profession A" stands for. That is what makes stage 2 possible: real data, for example from Israel, is loaded
into the same model instead of building a new one.

### What we do not assume

AI may destroy jobs, create them, or change them. Prices may fall because costs fall, or because people can no longer buy. Owners of assets may
gain from cheaper goods or lose when their assets lose value. The starting hypothesis is that work will **not** necessarily disappear, and that is also
only a hypothesis. Unemployment, prices, growth and inequality are **results of the run, never settings**.

### What it is not

- **Not a forecast.** It answers "what happens if", not "what will happen".
- **Not a list of professions at risk.** It is about the connection between the person and the economy.
- **Not a measure of people's worth.** A wage measures economic reward, not social value.
- **Not a website or a product at this stage.** It is a program that runs simulations.

### What makes it worth building

The research found good existing models for separate parts: some follow wealth, some follow moves between occupations, some follow prices, firms
and unemployment. It did not find one that joins all of these for the same people. That gap is our starting point. It is the finding of one survey, not proof
that nobody has done it.

### What must be true for us to trust it

Money is never created or lost without a defined mechanism: every payment leaves one side and reaches another. Without a shock the economy
stays stable. Results are shown as ranges over repeated runs and different assumptions, not as one line.

### Interview

Answers marked *(intent document)* come from the PDF and were not yet confirmed for stage 1.

| # | Question | Answer |
|---|---|---|
| 1 | Who is it for, and what should they be able to do with it? | Partly answered. *What:* define abstract professions and people with attributes, and play with them in simulation (maybe mathematically later). *Who:* not answered yet |
| 2 | Which questions must it answer? | *(intent document)* Under what conditions automation changes the distribution of income, assets, opportunity and purchasing power, and how the economy adapts over time |
| 3 | What is it **not**? | *(intent document)* Not an economic forecast; not an average unemployment prediction or a list of professions at risk |
| 4 | Which economy: an invented small one, Israel, or any country? | In stages. First a fully abstract economy: profession A, profession B, with attributes such as number of people and experience; no real names and no real data. Then real data from a specific economy, for example Israel, placed on the same abstraction to play real scenarios |
| 5 | What time span and step: months, quarters, years? | *(intent document)* A step of a month or a year, to be chosen; horizon 10-20 years |
| 6 | What does a person see at the end of a run? | *(intent document)* Employment and unemployment by age and profession, moves between sectors, income and wealth by decile, consumption, output, prices, real purchasing power, poverty, inequality, profit share, government revenue. Which of these belong in stage 1 is open |
| 7 | How will we know that it works? | *(intent document)* Consistent accounting, a stable run without a shock, sensitivity tests. Fit to real data belongs to stage 2 |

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
| Q2 | Is the basic unit a person or a household? The intent document says "the individual or the household"; in conversation the owner said "people" | OPEN |
| Q3 | Time step: a month or a year? | OPEN |
| Q4 | Which parts of the economy are in the first version? The intent document lists government, banks, credit, taxes and transfers, with foreign trade later | OPEN |
| Q5 | Who will use it: the owner alone, students, or others? | OPEN |

## 3. Decisions log

| Date | Decision | Why |
|---|---|---|
| 2027-01-01 | Work only on the spec for now; no simulator code | Owner's decision |
| 2027-01-01 | Build in stages: abstract model first, then a real-life model on the same abstraction | Owner's decision |
| 2027-01-01 | Stage 1 has no real profession names and no real data | Owner: it is about defining professions and people and playing with them |
| 2027-01-01 | Simulation first; mathematical analysis maybe later | Owner's decision |
| 2027-01-01 | Use the FullStackBKM development method, adapted for a Python simulator | Owner's own proven method |
