---
name: data-model-coach
description: >
  Design and explain the simulator's data model with the owner: agents, what each owns and owes, relationships, money flows,
  order of events, and the approval gate. Use before approving or changing docs/data_model.md.
  TRIGGER: "data model", "agents", "households", "firms", "balance sheet", "stock-flow", "relationships", "entities",
  "what do we store", "how does money move".
---

# Data model coach

Output: [docs/data_model.md](../../../docs/data_model.md). This is the most important gate in the project. Take it one part at a time.

## The walkthrough

1. **Nouns, facts, verbs.** From the approved thin spec: nouns are candidate agents (household, firm, bank), facts are fields (savings, age),
   verbs are relationships and flows (works for, owns, pays).
2. **Keep only what earns its place.** For each agent and field: which question from the spec needs it? None? Leave it out and list it in section 9.
3. **Relationships.** For each pair: can one A have many Bs? Can one B have many As? Does the link carry facts of its own, such as a wage on a job
   or a share of ownership? Then the link is a thing in itself.
4. **Two sides to everything.** For every asset ask "who owes this?", and for every payment "who receives it?" If there is no answer, the model leaks money.
   The usual leaks: firm profits nobody owns, interest from nowhere, payments to foreign AI suppliers, assets of people who die, unpaid debts.
5. **Person or household?** Work, age and skills belong to a person; savings, debts and spending are often shared. Settle this explicitly.
6. **Stock or flow?** A stock is an amount at a moment (savings). A flow is an amount per period (wage). Never mix them in one field.
7. **Stored or calculated?** Anything that can be calculated from other fields is not stored.
8. **Order of events.** What happens first within a period, and who sees which information when.
9. **Beginnings and endings.** Retirement, death, bankruptcy, default, a new firm, a new occupation.
10. **Walk one person through a shock.** A named example: loses a job in month 3, has savings for four months, a mortgage, and a neighbouring
    occupation she could move to. Follow each field through each period, with numbers. This finds most of the gaps.
11. **Test it with the spec's questions.** An awkward answer means the model needs work.

Explain economic terms in one sentence, with an engineering comparison when it truly helps: money in a closed economy is conserved
at each node, like current in a circuit.

## Before asking for approval

- [ ] Every financial asset row adds up to zero across agents
- [ ] Every flow has a payer and a receiver
- [ ] Every field has a unit and a planned source for its starting value
- [ ] What is left out is listed, with what it may distort
- [ ] Open questions are numbered, and each was asked by itself
- [ ] The owner described the model in his own words

Then **stop and wait**. Say plainly that changing it later costs more.
