---
name: develop
description: >
  The development process for this simulator: interview, thin spec, data model approval, full spec, backlog, and test-first
  sprints, with the local env and requirements files. Use to start or continue any work here.
  TRIGGER: "what's next", "continue", "where were we", "start the spec", "work on the spec", "interview me", "backlog",
  "plan a sprint", "start the sprint", "add a feature", "add this to the methodology".
---

# Develop the simulator

Source of truth: [docs/methodology.md](../../../docs/methodology.md). Read it in full at the start of the work.

## 1. Orient

Read `docs/spec.md`, `docs/data_model.md`, `docs/backlog.md` and `git log -5`. Find the first gate that is not passed and work on that one only.
Tell the owner in three lines: done, next, waiting on you. Respect the "Current phase" line in `CLAUDE.md`.

## 2. Work on the current step

**Interview.** One question at a time, from the table in `spec.md`. Offer two or three concrete options when that helps, and say which you
would choose and why. Record each answer in the table in the owner's meaning, not your own extension of it. Do not fill in an answer he did not give.

**Thin spec.** Half a page, plain words, including what it is not. Show it, then wait.

**Data model.** Use the `data-model-coach` skill. Stop for approval.

**Full spec.** Only after approval. High-level chapters: purpose, agents and rules of behaviour, markets, how a change is described, scenarios, starting data,
outputs, validation, limits. Give each requirement an ID. Each behaviour rule states its formula, where it comes from, and what it assumes.

**Backlog.** Epics, then sprints. The first sprint is the smallest whole economy that balances.

**Sprint** (only when the phase allows code):
1. List the items and the tests that will prove them. Get a yes.
2. Check the environment: `env/` exists and matches `requirements-dev.txt`.
3. For each item: failing test, see it fail, code, see it pass.
4. Run the `verify-simulator` skill.
5. Update the status and docs in the same commit. Show the owner the result as a chart or table, and what it does **not** show.

## 3. Economics in the spec

The research report in `docs/` is a starting point, not proof. Before a claim or formula from it enters the spec, open the original source
and check it. If you could not check it, write `UNVERIFIED` beside it.

## 4. End of a step

Commit with what and why. Tell the owner in two lines what now exists and the single next question or step.
Something went wrong or was corrected? Add the rule to the methodology and a dated line to the lessons log.
