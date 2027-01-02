# How we develop this simulator

Adapted from [FullStackBKM](https://github.com/avisalmon/FullStackBKM), `docs/building_an_app.md`. That method was built for
websites; this version keeps the development process and replaces the web parts with what a simulator needs.
It is a **living file**: when we learn something, it is added here with what happened and why it mattered.

## 1. The sequence

Each step waits for the owner before the next one starts.

| Step | Output | Gate |
|---|---|---|
| 1. Interview | Answers recorded in `spec.md`: who it is for, what question it answers, what it is **not** | Purpose and boundaries are clear |
| 2. Thin spec | `spec.md` section 0: one short chapter in plain words | Owner approves |
| 3. Data model | `data_model.md`: agents, what each one owns and owes, how they relate, how money moves | **Hard stop: owner approves, and can explain it in their own words** |
| 4. Full spec | The rest of `spec.md`, in high-level chapters | Owner approves |
| 5. Backlog | `backlog.md`: epics, then sprints, each item tied to a spec section | Owner approves the first sprint |
| 6. Sprints | Working, tested code, one sprint at a time | Definition of done, below |

**Why the data model comes before the full spec.** It is what everything else stands on, and it is expensive to change once code
depends on it. In a simulator it is most of the design: a missing debt or an unowned profit makes every later result wrong.

**Open questions stay open.** They are listed in the document with a number. Approving the document does not answer them;
each one is asked and answered by itself.

## 2. Spec and backlog

- `spec.md` says what and why. `backlog.md` says what is next and its status. They change together.
- Requirements get an ID (`REQ-1`, `REQ-2`, ...) when the full spec is written. A backlog item names the requirement it
  delivers, and a test names the requirement it proves.
- Status words: `IDEA`, `TODO`, `WIP`, `DONE`, `DROPPED`. Status changes in the same commit as the work.
- Decisions go in the spec's decisions log: date, decision, why.

## 3. Sprints

- A sprint is small and ends with something that runs and can be looked at, not with "half of a layer".
- At the start: list the items and the tests that will prove them.
- **Simplest whole economy first.** A tiny closed economy that balances comes before any detail. Then add one mechanism at a time,
  so that when a result changes we know what changed it.
- Research and real data are their own items. Prove a data source on one small slice before importing all of it.

**Definition of done**

- [ ] Tests were written first and pass; the whole suite passes, and we know how many tests ran
- [ ] Money balances in every period (section 5)
- [ ] `ruff check .` is clean
- [ ] Every new parameter has a source or is marked `ASSUMPTION`
- [ ] Somebody looked at the output as a chart and checked it makes sense against the inputs
- [ ] Spec, data model and backlog match the code
- [ ] Anything learned is in this file and in `lessons_log.md`

## 4. Test-driven development

Write the test, **see it fail**, write the smallest code that passes, then clean up.

- **Refusals first.** Bad input is rejected loudly: a negative population, shares that do not add up to 1, an unknown occupation.
- **Then the rules that must always hold** (section 5).
- **Then tiny worlds worked out by hand:** two households and one firm, with the answer calculated on paper.
- **Then direction:** if only the wage rises, household income must not fall. Use this only where theory is clear.
- **A test that cannot fail is worse than none.** Ask what change to the code would break it. Break the code on purpose once and watch it fail.
- **Never tune a test to match whatever the model prints.** That records the output; it does not check it.

## 5. What a simulator needs that a website does not

These are strong defaults. An exception is written down when it is made.

1. **Accounting always balances.** Every flow of money leaves one agent and reaches another. Every debt is somebody's asset.
   Checked in every period, in the code and in the tests. A run that fails the check stops; it is never "corrected" silently.
2. **Same seed, same result.** All randomness comes from the seed, never from global state. Each draw depends on seed, month, person and purpose, so one change does not reshuffle the rest.
   Each run saves its seed, parameters and code version next to its results.
3. **The baseline comes first.** With no change introduced, the economy must stay stable, within limits set in the spec.
   No result of a change is reported before this passes; otherwise we would be measuring the model's own drift.
4. **Parameters are data, not code.** They live in one place, each with a name, unit, value, source and range.
   No unexplained number inside a formula.
5. **Units are explicit:** period (month, quarter), currency, real or nominal, person or household.
6. **Results are ranges.** Many seeds, and a sensitivity check on the important assumptions. Never one line from one run.
7. **Three kinds of claim, always labelled:** fact from data, consequence of the model, or scenario that depends on assumptions.
8. **Outputs are not assumptions.** Unemployment, inequality and prices come out of the model. If one is set by hand, the spec says so.
9. **Model and presentation are separate.** The simulation runs without charts or a screen, so it can be tested and run many times.

## 6. Environment and dependencies

The environment lives on each computer and is never in git. The recipe for it is.

| In git | Never in git |
|---|---|
| `requirements.txt`: what the simulator needs to run | `env/`: the virtual environment |
| `requirements-dev.txt`: tests and linting | `.env`: secrets and local settings |
| Small, public input files with their source | Restricted or large data, run outputs |

```bash
python3 -m venv env
env/bin/python -m pip install -r requirements-dev.txt
```

On Windows: `python -m venv env`, then `.\env\Scripts\python.exe -m pip install -r requirements-dev.txt`.

Add a package to the file first, then install from the file. A package installed by hand works on one computer only.

## 7. Lessons brought over from FullStackBKM

Chosen because they apply here. The number is the mistake number in the original.

- **A test that cannot fail is worse than none** (3). Ask what change to the product would break it.
- **Perturb the property, not the line** (4). If breaking one guard changes nothing, something else may be holding it. Find it.
- **A rule applied only to the case that prompted it is not yet a rule** (16). Search for every place it applies.
- **A pipe hides a failure** (24). Never chain a commit after a piped test run; act on the test command's own exit code.
- **Imported knowledge is unverified until each fact is checked** (105). This includes our own deep research report.
- **Before adding a model, read what the approved data model says about it** (136).
- **Prove a data pipeline on one domain before running it wide** (139).
- **A green test run says how many tests ran** (148). Zero tests also looks green.
- **A new count of something already counted uses the same definition** (153). One function computes unemployment; everything calls it.
- **Report only what exists** (10). Never describe intent as progress.

## 8. Our own lessons

- **The use case is not the model.** Before naming something in the spec or the model, ask: is this the mechanism, or an example of it? Examples stay in
  scenarios. (2027-01-01: the first draft of the intent was built around AI; the owner wanted a model of change in general.)
- **Balanced money can still be nonsense.** Physical things need their own check: goods sold, hours worked, homes lived in. (2027-01-01: the first
  walkthrough balanced to the last digit while the firm sold goods it had never made.)
- **Write the rule you tested.** (2027-01-01: a tax rule was tested in one form and written in the spec in another that sounds the same; the written one was unstable twice as often.) Copy the formula, not its description.
- **A rule that brings stability can decide the answer.** (2027-01-01: "normal" levels made the economy stable, and also made unemployment return to its old level in every case.) After each fix ask: what can no longer happen?
- **Calculate the resting point, do not hope for it.** (2027-01-01: the start was "found by trying"; its result depended on the guess it began from. Once the start was calculated from a chosen unemployment, nothing moved.)
- **A test that leaves a part out says nothing about that part.** (2027-01-01: the tiny model had no machines and looked stable. With machines, a small push became long swings.) Beside every test write what was not in it.
- **Check a promise against the mechanism.** (2027-01-01: we wrote that the price level is anchored; in the test it stayed 60% lower. The rule only stopped the slide.) For each "always" or "returns" in the spec, name the test that shows it.
- **Let somebody rebuild it from the text.** (2027-01-02: a reviewer wrote his own program from the rules alone. Equal numbers prove that the text is clear, and every guess he had to make is a hole in it.)
- **When a result is surprisingly good, look inside one run first.** (2027-01-02: unemployment fell far below normal; the new firm had hired people who could do nothing.)
- **Check that more gives more.** (2027-01-02: a larger earthquake looked milder; the test program had forgotten that goods, and not only money, can be missing.)
- **Test with two of everything.** (2027-01-01: with one industry and one profession nothing could move between them; the first test with two showed endless waves of pay and retraining.)
- **A price rule needs a limit.** (2027-01-02: a shortage raised a price every month, for 20 years. It was hidden in the core, where shortages are short.)
- **Add a row that has only the suspected cause.** (2027-01-02: a new product got the credit for bringing jobs back; the extra spending alone did the same.)
- **After changing an approved rule, run everything again, not one run.** (2027-01-02: one run of each size said that the earthquakes stayed nearly the same. The full runs, with one more correction, did not.)
- **An answer closes its question in the same commit.** (2027-01-02: the owner answered who the simulator is for, and the decision was logged, but the interview table still said "not answered yet".) After each decision, search all documents for the question it answers.
- **Before leaving a part out, ask what it holds in place.** (2027-01-02: imports without an exchange rate took money out for 20 years, and looked like a disaster caused by AI.) Every flow that leaves needs something that brings it back, or a limit.
- **When a result never changes sign, look for the rule that fixes it, before explaining it.** (2027-01-02: unemployment rose in all 279 settings. We wrote that new products and another rule were missing. Ten reviewers found three quiet choices, about savings, purchases of the government and who keeps a saving; with all three changed the jobs came back.) Change one choice of form at a time, not only numbers.
- **Run a policy in the world in which people really live.** (2027-01-02: retraining seemed to decide everything in the core. When people were replaced by young adults, who choose a profession, most of its advantage was gone.) Before comparing policies, ask who else could do the same without them.
- **Test growth, not only standing still.** (2027-01-02: the speed at which firms buy machines was chosen so that a quiet economy does not swing. An economy that grew by 2% a year outran it, and jobs were lost that had nothing to do with technology.)
- **The same name on two screens means the same runs.** (2027-01-02: two drawn screens showed different numbers for the same thing, because one came from the experiment in which moving is hard.) Before showing screens together, follow one number through all of them.
- **Beside each average, count who is on the other side of it.** (2027-01-02: the main screen said that all kinds of family gain on average. It was true, and it hid that 15% of the families with both in A could buy clearly less in year 5.)
