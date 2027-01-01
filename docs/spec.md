# Simulator spec

> Status: **interview in progress.** Nothing below is decided until it is written here and approved.
> Method: [methodology.md](methodology.md). Background: [deep research report](AI_Economy_Deep_Research_Report_HE.md),
> [research intent](AI_Economy_Model_Intent_HE.pdf). These are input to the spec, not decisions.

## 0. What this is (thin spec)

_(One short chapter in plain words, written after the interview. Who it is for, what question it answers, what it is **not**.)_

### Interview

| # | Question | Answer |
|---|---|---|
| 1 | Who is it for, and what should they be able to do with it? | Partly answered. *What:* define abstract professions and people with attributes, and play with them in simulation (maybe mathematically later). *Who:* not answered yet |
| 2 | Which questions must it answer? | |
| 3 | What is it **not**? | |
| 4 | Which economy: an invented small one, Israel, or any country? | In stages. First a fully abstract economy: profession A, profession B, with attributes such as number of people and experience; no real names and no real data. Then real data from a specific economy, for example Israel, placed on the same abstraction to play real scenarios |
| 5 | What time span and step: months, quarters, years? | |
| 6 | What does a person see at the end of a run? | |
| 7 | How will we know that it works? | |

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

## 3. Decisions log

| Date | Decision | Why |
|---|---|---|
| 2027-01-01 | Work only on the spec for now; no simulator code | Owner's decision |
| 2027-01-01 | Build in stages: abstract model first, then a real-life model on the same abstraction | Owner's decision |
| 2027-01-01 | Stage 1 has no real profession names and no real data | Owner: it is about defining professions and people and playing with them |
| 2027-01-01 | Simulation first; mathematical analysis maybe later | Owner's decision |
| 2027-01-01 | Use the FullStackBKM development method, adapted for a Python simulator | Owner's own proven method |
