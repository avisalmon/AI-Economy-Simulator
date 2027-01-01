---
name: verify-simulator
description: >
  Check the work: that the documents agree during the spec phase, and, once there is code, that tests pass, money balances,
  runs are reproducible, the baseline is stable and results are reported honestly.
  TRIGGER: "verify", "is it right", "check the model", "can I trust this", "sprint done", "review the results", "check the spec".
---

# Verify the simulator

Report each line as **PASS**, **WARN** (the owner may decide to live with it) or **FAIL** (fix before going on), and say why it matters.
A check that was not run is reported as **NOT RUN**, never as a pass.

## While we have only documents

- [ ] Spec, data model and backlog do not contradict each other
- [ ] Every requirement can be tested; "realistic" is not testable
- [ ] Every agent and field is needed by some requirement
- [ ] Every claim has a source that was opened, or is marked `ASSUMPTION` or `UNVERIFIED`
- [ ] No result is assumed in advance: unemployment, inequality and prices come out of the model
- [ ] No gate was passed without the owner's approval
- [ ] Open questions are listed, not buried in the text

## Once there is code

Use the interpreter in `env/`.

1. `env/bin/python -m pytest -q`: passes, and the number of tests is what we expect. Look at the command's own exit code, never through a pipe.
2. `env/bin/python -m ruff check .`
3. **Money balances** in every period of a full run, not only at the end.
4. **Same seed twice:** identical results. **Different seeds:** different results.
5. **Baseline:** with no change, the economy stays within the limits set in the spec.
6. **A change of size zero** gives exactly the baseline.
7. **Extremes:** nobody works, everything is automated, no savings. It must behave sensibly or refuse clearly.
8. **Break it on purpose:** disable one accounting rule and confirm the check catches it. Restore it.
9. **Look at the charts** and compare the numbers with the inputs.
10. `git status --short`: no `env/`, `.env`, restricted data or run outputs.

## Before anyone relies on a result

- [ ] A range over many seeds, not one run
- [ ] The assumptions that move the result most are named
- [ ] It is labelled: fact from data, consequence of the model, or scenario
- [ ] The limits are stated next to the result, not in an appendix
