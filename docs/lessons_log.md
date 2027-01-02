# What we learned, by date

Newest first. One or two lines each: the rule and what caused it. The full rule goes in [methodology.md](methodology.md).

## 2027-01-02, epic 1

- **Test with an example in which nothing is equal.** Cause: in the core example A and B have the same pay and number of people, and X and Y the same margin and machines. A swapped index would have given every printed number.
- **Break the output too, not only the calculation.** Cause: all tests of the numbers passed while 16 of 16 breaks in the printed report went unnoticed, such as cost and price under each other's title.
- **A balanced start can be impossible.** Cause: a firm that loses money every month was accepted, because a negative tax and a negative dividend closed the sum. Check the signs, not only the sums.
- **A month at rest proves little.** Cause: ten broken programs gave the same quiet month as the right one, and 55 of 115 breaks of the engine were not noticed. Each rule is also tested from a pushed state, by firm, with every setting moved.
- **A limit that the program calculates for itself can excuse everything.** Cause: with very large units the report allowed 2,022 of "rounding" and said that nothing moved. A limit needs a limit: too coarse is refused.
- **Try the advice that a message gives.** Cause: the message named a wage that was refused when typed, and settings that did not help.
- **Small steps are not a small error.** Cause: "stop when nothing moves by more than one part in a billion" left an error of 3 in a million in the result.

## 2027-01-02

- **Beside each average, count who is on the other side of it.** Cause: "families with both in A gain 5%" hid that about one in seven of them lost by more than 5%. Five designers saw it; we had not.
- **The same name on two screens means the same runs.** Cause: "jobs, year 10, do nothing" read −3.3 on one drawn screen and −3.6 on another, because they came from two experiments (REQ-140).
- **Test growth, not only standing still.** Cause: a speed that was right for a quiet economy was too slow for one that grows by 2% a year.
- **Run a policy in the world in which people really live.** Cause: reskilling looked decisive only because nobody in the model was ever young.
- **When a result never changes sign, look for the rule that fixes it, before explaining it.** Cause: job loss in every setting was explained by missing parts; three quiet choices decided it.
- **Before leaving a part out, ask what it holds in place.** Cause: Claude advised to leave out the exchange rate; the first test drained the whole country of money.
- **An answer closes its question in the same commit.** Cause: the interview table still said "not answered yet" a day after the owner answered; he found it.
- **A price rule needs a limit.** Cause: a shortage pushed prices up for 20 years. Nobody saw it in the core, where shortages are short; a new product showed it.
- **Add a row that has only the suspected cause.** Cause: the new product got the credit for the extra spending.
- **After changing an approved rule, run everything again, not one run.** Cause: we said the earthquakes stayed nearly the same, and the full runs showed they did not.
- **When a result is surprisingly good, look inside one run first.** Cause: idle people counted as a success.
- **Let somebody rebuild it from the text.** Cause: about a dozen hidden guesses, found only this way.
- **Check that more gives more.** Cause: hardship counted only missing money.

## 2027-01-01

- **Test with two of everything.** Cause: waves between two professions, invisible with one.
- **Calculate the resting point.** Cause: the ending depended on a starting guess.
- **Write what a test leaves out.** Cause: a stable test without machines.
- **Check a promise against the mechanism.** Cause: "prices are anchored" was not true.
- **Write the rule you tested,** not one that sounds like it. Cause: the tax rule.
- **A stabilizing rule can decide the answer.** Cause: "normal" unemployment.
- **Balanced money can still be nonsense.** In the first walkthrough every account added up while the firm sold goods it had never made. Check things as well
  as money, and read the results, not only the check.

- **The use case is not the model.** The first draft of the intent was written around AI, because the repo and the research are about AI.
  The owner corrected it: the model is about any change. Before naming something in the model, ask whether it is the mechanism or only an example of it.

- **A beautiful gesture can say something false (2027-01-02).** A sheet that rolls sideways over a chart of years says "later", whatever its title says. We knew the danger and wrote it down as a weak point, instead of removing it. All six outside reviewers fell into it.
  Rule: a known danger that a small change can remove is removed before a review, not listed.
- **What stands side by side is compared (2027-01-02).** People showed two groups from one world and the third from another, and nobody here noticed, because each half was correct. Rule: REQ-156, and look at each picture as somebody who reads no labels.
- **One year is not a result (2027-01-02).** A table for years 3, 10 and 20 said that reskilling costs jobs in year 20. The economy was swinging, and reskilling had only shifted the swing. Rule: REQ-170, averages over a period; and when a result changes its sign between two years, look at the whole line first.
- **A title must hold for the weak case too (2027-01-02).** "Reskilling helps jobs for ten years" was true for training that never fails. We had already run the weak case and did not look at it. Rule: REQ-116, a title may say only what holds also when the help works half as well.
- **Compare a policy with plain spending (2027-01-02).** On sheet 1 two thirds of the early gain was the money and not the training. Rule: REQ-117.
- **A test that looks in one direction approves the opposite error (2027-01-02).** Our history test asked only whether jobs disappear, so the sheet that gains too many passed. Rule: every test has two sides, or says why not.
- **Averages are not an excuse (2027-01-02).** After "one year misleads" we stopped looking at the loss that the averages still showed. More runs showed that it was real. Rule: when an explanation makes an unwelcome number go away, run it again with new luck.
- **Who delivers a number may not grade it (2027-01-02).** A record could call itself an official total. Rule: REQ-171.
- **A list "for the next sprint" is read when that sprint ends, too (2027-01-02).** The conditions for the normal loan were promised for sprint 2b and forgotten, although all tests passed: no test knew of the promise. It was found only by reading the list again before the review. Rule: before the review after a sprint, go through the "for the next sprints" list of the page before, line by line.
