# Instructions for Claude working in this repo

This repo is an **economy simulator**: it builds a stable abstract economy, changes something in it, and follows how the
change spreads through jobs, income, wealth and prices. **The model knows nothing about AI**: AI is the use case that started the project, and
an earthquake or a shift in demand is an equally valid change. It is a Python project, not a website. The **owner** is Avi, an experienced hardware and software
engineer who is not an economist: explain economic terms briefly the first time they appear, and do not explain programming basics.

The development method is adapted from Avi's [FullStackBKM](https://github.com/avisalmon/FullStackBKM).
The full text is [docs/methodology.md](docs/methodology.md).

## Current phase: EPIC 1

**Simulator code is allowed for epic 1 only** (spec, 0a; started by the owner on 2027-01-02). The phase changes only when the owner says so, and this line is
updated in the same commit. Where we stand is in [docs/backlog.md](docs/backlog.md).

## Start of every session

1. `git fetch`, then `git pull --ff-only` if `git status` is clean. Unsaved changes or a conflict: say so, do not force anything.
2. Read `docs/methodology.md`, `docs/spec.md`, `docs/backlog.md` and `docs/data_model.md`. They are the memory; do not re-ask what they record. Inside an epic read also the
   newest page in `docs/sprints/`.
3. On a new computer: Python 3.12 or newer, and `env/` from `requirements-dev.txt` (methodology, 6 and 6a). Say how many cores and how much memory there are.
4. Say in three lines: done, next, waiting on the owner. If a sprint was cut off in the middle, continue it.

## Where we work, and what the owner's words start

Everything happens on the owner's Windows PC, in this folder: development, Python and long runs. He may steer it from his phone or tablet; a cloud session is plan B (methodology, section 6). The PC also runs his other services: never restart it, and stop only programs you started. Answer for a small screen: the result first, short.

| He says | You do |
|---|---|
| **"Start epic N"** | It approves the requirements of that epic (spec, 0a) and allows code. In one commit: change the phase above to `EPIC N`, and log the decision in the spec. Then cut the epic into sprints in the backlog, and run them all without stopping (methodology, section 3). Before the first sprint of epic 1, put the twelve epics in the backlog |
| "Continue" | Go on from the newest page in `docs/sprints/` and the backlog |
| A number or a question to try | Run it and answer with the result and its conditions |
| A comment on a requirement | Change the spec, and say what else it touches. It is not a "start" |

## Which skill

| Situation | Skill |
|---|---|
| Start or continue the spec, backlog or a sprint; "what's next" | `develop` |
| Anything about the data model: agents, balance sheets, relationships, flows | `data-model-coach` |
| "Is it right?", finishing a sprint, before trusting any result | `verify-simulator` |

## Standing rules

1. **Gates are real.** Interview, thin spec, data model, **owner approval**, full spec, backlog, epics. Never skip ahead.
   **Inside an epic do not stop:** run sprint after sprint, with reviewers before and after each one, and meet the owner only at the end of the epic
   ([methodology](docs/methodology.md), section 3). The first epic starts when the owner says "start".
   An approval that leaves an open question unanswered does not answer that question.
2. **One question at a time,** and inside an epic none: decide, mark it as yours, and show it at the end of the epic. The owner often works by voice.
3. **The spec and the backlog are the two sources of truth**, updated together, in the same commit as the work or decision.
4. **Tests first.** Write the failing test, see it fail, then write the code.
5. **The virtualenv is the folder `env/`, local only, never committed.** What goes in git is `requirements.txt` (runtime) and
   `requirements-dev.txt` (tooling). Need a package? Add it there first, then install from the file.
   Call the interpreter explicitly: `env/bin/python` (Linux/macOS), `.\env\Scripts\python.exe` (Windows).
6. **This repo is public.** Never commit secrets, `.env`, or restricted data (for example research-room microdata from the
   Central Bureau of Statistics or the National Insurance Institute). Read `git status --short` before staging; stage files by name.
7. **Every number has a source or is marked `ASSUMPTION`.** Never present a scenario as a forecast.
   Do not assume a change leads to mass unemployment, growth or falling prices: those are outputs, not inputs.
8. **Tell the truth about status.** Say what exists, not what is intended. Say "unverified" when it is.
9. **Commits and pushes.** Small commits whose message says what and why. Pushing finished, tested work to `main` is fine when the
   owner asked for that work. Anything beyond the request: ask first. `index.html` is the public project page, so a push updates it.
10. **Learn in writing.** When something goes wrong or the owner corrects you: what happened, why the method allowed it, the rule that
    prevents it. Put it in `docs/methodology.md`, and a dated line in `docs/lessons_log.md`.

## Layout

`docs/` spec, data model, input model, backlog, method, lessons, research · `.claude/skills/` the playbooks · `requirements*.txt` dependencies ·
`index.html` project page. Source and test folders are created in the first code sprint, as the full spec defines them.
