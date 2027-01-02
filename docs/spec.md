# Simulator spec

> Status: **section 0 approved on 2027-01-01, the model definition of the core on 2027-01-02.** On the same day ten reviewers read everything ([reviews](reviews.md)) and the owner said: adopt the recommendations and fix it. So the two earlier corrections of the core, the rules for new products and policies, and the corrections of this revision are **adopted by the owner**. The corrections themselves were tried in a throwaway program, but **nobody has reviewed them yet**. Draft: the input model, technology (1.12), the screen (1.13), and the parts that come late in 1.10a. What is open is in [section 2](#2-open-questions). Words are explained in the [glossary](glossary.md).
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

### Who it is for, and what it should let us say

**Decided by the owner.** Anyone can use it. The main goal is that the owner can answer questions of the form **"will AI do ...?"**, and **show, by simulation, how the economy adapts** to a change.

What this means for the rest of the spec *(Claude's reading)*:

- *Anyone* means: anyone can download it and run it on their own computer. A public web site is not planned at this stage.
- The model still knows nothing about AI. A question about AI is translated into a change, for example "this product needs 40% less work of profession A, over 5 years", and the translation is shown with the answer.
- The answer is never only yes or no. It has the form "**in this economy, yes if ..., no if ...**", or "undetermined", and says who is hurt and in what order.
- It also helps to **choose a policy**: for example, if we invest in reskilling, what changes compared with doing nothing (REQ-115)? This is the second purpose, set by the owner.
- The user can assume that **new products** appear which need updated skills (REQ-114).
- The way the economy adapts is shown month by month, not only the end.
- Somebody who knows no economics must be able to start from a ready example, and must not be able to mistake a scenario for a forecast.
- **Limit of the core:** it cannot answer "will AI cause unemployment?", because the direction is built in (REQ-112). The big review found why: three quiet choices about savings, purchases of the government, and who keeps a saving. So every result about jobs is now shown for two sets of these choices (REQ-130).

### What the tool gives: the guess that decides

**Adopted after the big review.** Many inputs are guesses, so the tool does not say "AI will do this". It says **"yes if ..., no if ..."**, and names **the guess on which the answer turns, and the value at which it turns**. That sentence is the main result; numbers come after it.

| Kind of question | Example | What the tool may say |
|---|---|---|
| Can answer | Who is hurt first, by which road? Which of two changes, or of two policies, is worse for whom? | An order, if it holds (REQ-111) |
| Only with conditions | How many jobs remain? Does a new product help? | "Yes if ..., no if ..." |
| Never | When will it happen? How many people in a real country? | It refuses to put it that way |

Part of each answer was typed in: the user says which profession a driver reaches. What the model adds is the rest: partners, other industries, prices, and who can move. So each result is shown beside the **simple guess**: who would be hurt if every lost job were only a lost wage, and nothing else moved (REQ-133).

### How good is good enough

**Decided by the owner.** The model does not need to be an accurate copy of the world. It needs to be good enough to **estimate the influence of changes and shocks**.

| It must | It does not have to |
|---|---|
| Show the direction of an effect, and roughly how large it is compared with other effects | Give the right number for a real country |
| Show who is hit first, who later, and by which road | Contain everything that exists in an economy |
| Compare two changes, or the same change under two conditions | Say what will happen, or when |
| Say when an answer depends on a guess | Have no guesses |

So a missing detail is a fault only if it could turn an answer around: change the direction, the order of who is hurt, or which of two changes is worse. Otherwise it is noted, and the model stays simple.

### The economy by itself: the government does not react

**Decided by the owner.** We want to see how the **economy** responds to a change: people, firms, wages and prices. If the government also acted to help, we would measure the help and the economy together, and could not tell them apart.
So the government behaves as it does when everything is stable, as in an experiment in which one thing is changed and the rest is held still.

| The government | In the model |
|---|---|
| Goes on as before | The same welfare rules, the same purchases, the same public jobs. A person who loses a job receives the benefit that the rule already gave; that is not a reaction |
| Keeps its books | It borrows when it receives less than it pays, and its tax rates then move slowly until the debt stops growing, near a **fixed** goal. So it does not add money without end. This is the only thing that moves (**decided**; the reason is below) |
| Does **not** do | New help, new spending, changed rules, pushing prices or jobs back, lowering interest to help |

**Help by the government is a separate experiment.** It is a change like any other, chosen by the user, and is compared with the run without it. Then we can say what the economy does alone, and what the help adds.

**Why tax rates are not simply frozen.** We tried it in the tiny model (300 random settings, one industry). With frozen rates only 5 settled after a technology change, and prices fell almost to zero, because nothing held them. With rates that follow the debt 223 settled.

**What we accept because of this.** After a permanent change prices may settle at a new level and not return to the old one. They stop, but they are not pushed back. A bad ending in this model means "the economy alone did not recover", not "nothing could be done".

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

The questions this chapter started from, with the newest answers. *(PDF)* = from the intent document, not confirmed by the owner in conversation.

| # | Question | Answer | Status |
|---|---|---|---|
| 1 | Who is it for, and what should they be able to do with it? | Anyone can use it. The main goal is that the owner can answer "will AI do ...?" and show how the economy adapts; the second is to help choose a policy | ANSWERED |
| 2 | Which questions must it answer? | How a change spreads, who is hurt and who gains, in what order, and where the economy settles; and what a policy changes compared with doing nothing. The full list is in the data model, section 8. *(PDF)* The distribution of income, assets, opportunity and purchasing power | ANSWERED: the list was adopted with Q8 (section 2) |
| 3 | What is it **not**? | See "What it is not" above. *(PDF)* Not a forecast, and not a list of professions at risk | ANSWERED: approved with section 0 |
| 4 | Which economy: an invented small one, Israel, or any country? | In stages: first an abstract one, with no real names or data; then real data, for example from Israel, on the same abstraction | ANSWERED |
| 5 | What time span and step? | A step of one month. The user chooses the length; by default 20 years after the change, and results are read after 3, 10 and 20 years | ANSWERED (length: adopted after the big review) |
| 6 | What does a person see at the end of a run? | *(PDF)* Employment and unemployment by age and profession, moves between sectors, income and wealth by decile, consumption, output, prices, purchasing power, poverty, inequality, profit share, government revenue. REQ-79 to 86 and chapter 1.13 propose an answer. **Owner:** the user must see what is happening to the economy: the **trend** of each main number over time, for example how pay goes down, for each group separately | ANSWERED: 1.13 and 1.13a; the owner chose the style |
| 7 | How will we know that it works? | It is good enough to estimate the influence of changes, not an accurate copy of the world. Money balances, it is stable without a change, and a conclusion survives other settings (1.8, 1.10) | ANSWERED; the limits in numbers are proposals |

### Stages

| Stage | What it is | Status |
|---|---|---|
| 1. Abstract model | Professions, people and their attributes are defined by the user. No real names, no real data. Simulation first | Being specified now |
| 2. Real-life model | Data from a specific economy, for example Israel, fills the same abstraction | Later |
| 3. Beyond | Open. A mathematical treatment is one possibility the owner mentioned | Not defined |

## 0a. The road: twelve epics

> **The twelve epics are adopted by the owner (2027-01-02),** after three reviewers ([reviews](reviews.md#are-these-the-right-epics-three-reviewers)). **The requirements of epic 1 are approved by the owner, and epic 1 has started (2027-01-02).** The intent paragraphs, and the requirements of epics 2 to 5, were written by Claude and wait for the owner's review.

Each epic ends with something one can run or learn from. Epics 1 to 5 together are the first useful version (1.10a).

**How to read the requirements.** They say what must exist, and be true, when an epic is finished. The rules themselves stand in chapter 1 and are not repeated: the last column says where. If the two ever differ, chapter 1 wins, and the difference is a fault to correct. Epics 6 to 12 have only their intent so far. A requirement's number is only its name, so the numbers do not always run in order.

### Epic 1. A small economy that stands still

**Intent.** Before we can ask what a change does, we need an economy in which nothing happens by itself. We build the smallest whole one: families, two professions, two products, a bank and a government, as in the [core example](core.md). People still lose and find jobs every month, firms buy and sell, and taxes are paid, but the averages stay where they are for 20 years, and every coin can be followed from one hand to another. If this economy drifted, or lost money, everything we later say about a change would be worthless.

| ID | When the epic is finished | Rules |
|---|---|---|
| REQ-178 | **Described in files.** The economy of the core example is written in the exact form of the input model, and a user can copy it and change its numbers. A wrong file is refused before the run, with what is wrong and where | REQ-1, 3, 6 to 8, 118, 134 |
| REQ-179 | **The people.** From that description the program creates 1,000 working adults in 500 families, each with a profession, age, experience, ability, partner and savings. The requested totals come out exactly | REQ-10 to 12, 14 |
| REQ-180 | **The start is calculated, not searched for.** It gives the numbers of the core example, section 3, to the last printed digit | REQ-13, 76 |
| REQ-181 | **A month** has twelve steps, always in the same order, and each rule runs only in its own step | REQ-64, 65 |
| REQ-182 | **Families** receive income, pay for their needs first, then buy extras or save. Who is short gives up the least necessary first | REQ-20, 21, 23 to 27 |
| REQ-183 | **Work.** People leave jobs, look for work, are hired or dismissed, gain experience and retrain, also in quiet times. Pay follows how hard it is to find people | REQ-30 to 39 |
| REQ-184 | **Firms** plan, produce, set a price, buy machines and pay their owners | REQ-40 to 47 |
| REQ-185 | **The bank and the government** lend, tax, pay help, buy and employ. The government does not react, and only its tax rates follow its debt | REQ-50 to 54, 56, 58, 69, 110 |
| REQ-186 | **Nothing appears or vanishes.** Each month all money and all things are counted. If one unit is missing, the run stops and says where. A test that breaks a payment on purpose is caught | REQ-70, 71, 97 |
| REQ-187 | **Exact check, with averages and without luck.** One month gives the table of the core example, section 4, to the last printed digit, and in 240 months no number moves | REQ-76, 113 |
| REQ-188 | **It stands still with single people and luck.** Without a change, the economy stays within the limits of REQ-74, and close to the core example, section 7, test 3 | REQ-74, 76, 90 |
| REQ-189 | **It comes back after a small push.** Families spend 3% or 10% more or less for 3 months, and the economy returns and stays there. These pushes are built-in tests. The user cannot yet enter a change | REQ-75 |
| REQ-190 | **Both sheets exist from the first day.** They begin at the same start, and each passes REQ-186 to 189 by itself | REQ-130 |
| REQ-191 | **Repeatable.** The same files and the same seed give exactly the same result, and the result carries the files, the seed and the version that made it | REQ-72, 85 |
| REQ-192 | **One command in the terminal** runs it, and writes a table with a row for each month, and a plain chart of jobs, pay, prices, production and government debt. The time of a run is measured. If it is slower than REQ-96, it is made faster before epic 2 | REQ-79, 80, 84, 95, 96, 98 |

**Built in two halves:** first with averages and without luck, up to the exact check (REQ-187), then with single people.

**Not here:** a change made by the user, people who grow old, and any conclusion about an economy.

### Epic 2. Something changes

**Intent.** Now one thing changes: a product needs less work of one profession, over some years. We follow what comes after, month by month: who loses a job, whose pay moves, what becomes cheaper, and how this reaches people who had nothing to do with it. Every result is the difference between two runs with the same luck, one with the change and one without it. We look at families, because two people who lose the same job do not live through the same thing. This epic tests whether the mechanism works. It gives no conclusion yet, because in it nobody grows old and nobody starts to work.

| ID | When the epic is finished | Rules |
|---|---|---|
| REQ-193 | **A change is a file of its own.** The economy is not touched, so it can meet many changes. Several changes can run together. Only a cause can be changed: a file that sets unemployment or a price is refused | REQ-2, 60 to 62 |
| REQ-194 | **The main change:** one product needs less, or more, work of one profession. The user says how much, when it starts, over how many years or at once, and whether it stays | REQ-60; [input model](input_model.md), section 5 |
| REQ-195 | **The other changes of the core example** can be run too: part of the machines is destroyed, taste moves from one product to the other, and everybody spends less for some months. They are there to test the model with something that is not about work | REQ-60, 76 |
| REQ-196 | **The change goes only through the recipe.** The firm needs less work, its cost falls, and a part of the saving reaches the price. Jobs, pay and sales then follow from the normal rules, and nothing sets them directly | REQ-31, 42, 47, 48 |
| REQ-197 | **Exact check.** With averages, the first month of a change gives the tables of the core example, section 5, to the last printed digit | REQ-76, 113 |
| REQ-198 | **Always two runs with the same luck,** with and without the change. A change of size zero gives exactly the run without a change | REQ-4, 72, 73 |
| REQ-199 | **Who is hurt.** For families with both adults in A, one in each, and both in B: what they can buy on average, and how many of them can buy clearly less. Each family is compared with itself | REQ-81, 84, 154 |
| REQ-200 | **In what order, and by which road.** For jobs, pay, prices and production, and for each kind of family, the result says in which year it first moved clearly away from *no change*. It says "came after", not "because of" | REQ-139, 169 |
| REQ-201 | **Who goes short.** How many families miss part of their needs because of the change, for the poor families and for all | REQ-12, 25 |
| REQ-202 | **Jobs are never one number.** They are shown for both sheets, with *no change* beside each. If the sheets disagree, the result says *undetermined* | REQ-112, 130 |
| REQ-217 | **A difference gets one of three words:** clear, too small to matter, or not known yet. The number of runs stands beside it | REQ-90, 169, 170 |
| REQ-231 | **Who moves, and who gets stuck.** For the people who lost a job because of the change: how many found work in the same profession, how many moved to another one, how many are learning, and how many have been out of work for more than a year. For the last group the result says what stood in the way: no open jobs, too long a way to other skills, too few working years left, or a training that failed | REQ-33, 34, 80 |
| REQ-232 | **Who receives the saving.** For one unit of the product, each month, against *no change*: what the saved work would have cost = the fall in price (buyers) + the rise in the firm's profit for one unit (owners) + the rise in pay for the work still needed (workers) + what machines and materials cost more. Each part can be negative, and the four always add up | REQ-42, 47 |
| REQ-233 | **Many runs together.** One command starts a list of runs, uses all the cores of the computer, can be stopped and continued, and collects the results into one table | REQ-88, 90; 1.12 |
| REQ-203 | **One family can be followed** month by month: work, income, needs and savings, with the change and without it | REQ-83 |
| REQ-204 | **The model did not choose the winner.** In an economy where A and B are alike in everything, swapping their names swaps the result. And when X needs **more** work of A instead of less, the order of the three kinds of family in year 3 turns round | REQ-77, 111 |
| REQ-205 | **The simple guess stands beside the result:** the same lost jobs, counted only as lost wages. If it gives the same order of families, the result says that the model added nothing to it | REQ-133 |
| REQ-206 | **Compared with the core example.** For each of its changes, with 30 runs: the same order of families and the same direction of hardship, where section 7, test 4 asks for it. If not, both programs are examined; neither is right by itself | REQ-76 |
| REQ-207 | **Shown as tables and plain charts,** averaged over periods after the first years. Every page says "invented economy, not a forecast", and until epic 3 also "test: nobody grows old here" | REQ-140, 170, 175 |

**Not here:** AI with a pace for each industry (epic 7) or with a price (epic 9), new products (epic 8), help (epic 5).

### Epic 3. People come and go

**Intent.** In the first two epics the same people work for ever, so a profession can shrink only if somebody is dismissed or retrains. In life much of it happens quietly: older people stop working, and young people choose something else. We add exactly this and nothing more, because in our trials it changed the answer about who stays behind. Then we hold the model against long experience: for a very long time work has become more efficient each year, and unemployment did not keep rising or falling. From here on a result may be read as a result, with its conditions beside it.

| ID | When the epic is finished | Rules |
|---|---|---|
| REQ-208 | **People grow older, and are replaced.** Who reaches the end of working life stops, and a young adult takes the place in the same family. The number of people, and the family's money, stay as they were | REQ-5, 129 |
| REQ-209 | **The young choose a profession** by what it pays and how easy it is to find work there, so a shrinking profession gets fewer of them. They begin without experience, with an ability of their own, and without a benefit before their first job | REQ-15, 129 |
| REQ-210 | **Poor families stay a part of the economy.** With no change, the share of them that goes short does not move by more than 2 points between the first and the last ten years of 40 (`ASSUMPTION`) | REQ-129 |
| REQ-211 | **It can be switched off,** and then every result is exactly the one of epic 2 | REQ-5, 72 |
| REQ-212 | **It still stands still.** The checks REQ-186 and 188 to 190 pass again with people who come and go | REQ-70, 71, 74, 75 |
| REQ-213 | **The changes of epic 2 are run again,** with and without replacement, side by side. So one sees what the young people do and what the rest of the economy does | REQ-4, 129 |
| REQ-214 | **The history test** is one command: every product needs 1% less work each year for 20 years, and then 2%. The result is reported for both sheets and in both directions. **A sheet that fails is a finding and does not stop the epic** | REQ-131 |
| REQ-215 | **Each change shows its speed:** the part of all work that it saves in a year. Beside every number of jobs stands whether that sheet passed the history test at this speed. If one of them did not, jobs are *undetermined* | REQ-112, 131 |
| REQ-216 | **The verdict:** ends well, does not end well, or undetermined, and what decided it. It is read over years 5 to 10 and 10 to 20 | REQ-86 |
| REQ-234 | **Who is hurt, in other groups:** by age and by wealth, and how unequal income and wealth become | REQ-81, 82 |
| REQ-218 | **What may be said from here on:** a result for these settings. Until epic 4 every page also says "the guesses were not tested" | REQ-91, 111 |

**Not here:** repairing a sheet that fails the history test (epic 4); pensions, births, deaths and children who grow up (epic 10); education (epic 12).

### Epic 4. How sure are we?

**Intent.** The model is full of guesses, and almost any answer can be produced by choosing them. This epic turns that weakness into the main result. Each guess is moved from its low to its high value, and we see which ones change the answer, and at which value. So the tool does not say "there will be fewer jobs". It says "yes if, no if", and names the one fact that is worth finding out in the real world. Here we also try to repair what we already know is wrong: both sheets fail the history test, and as long as they do, the tool can hardly say anything about the number of jobs. It comes before help, because a repair may change the model, and then every result about help would have to be made again.

| ID | When the epic is finished | Rules |
|---|---|---|
| REQ-235 | **The list of guesses.** Each guess that could decide an answer has a low, an expected and a high value, fixed before the runs. A later change of them is logged | REQ-91, 93, 120 |
| REQ-236 | **One guess at a time,** on both sheets: how far it moves jobs, and whether it changes the order of who is hurt. The guesses are listed from the strongest to the weakest | REQ-91 |
| REQ-237 | **The value at which the answer turns** is found for each guess that matters, or the result says that it does not turn inside its range | REQ-132 |
| REQ-238 | **Guesses together.** The three strongest are run at their low and high values in all combinations, and 60 settings are drawn over all ranges. We say that one group is hit harder only if that is so in at least 80% of them | REQ-88, 93, 111 |
| REQ-239 | **The repair.** We search for settings that pass the history test in both directions, at 1% and at 2% a year. The search stays inside the ranges of 1.14, and includes the three choices that make the sheets, and firms that use more or fewer people when pay changes | REQ-49, 130, 131 |
| REQ-240 | **The repair is not its own proof.** Settings that were chosen because they pass the test prove nothing by passing it. So they are judged by other facts that were not used in the search. The limits and sources of these facts are written before the search starts | REQ-78 |
| REQ-241 | **Both endings are allowed.** If settings are found, the owner decides whether they replace a sheet or stand beside the two, and the results of epics 2 and 3 are made again. If none are found, that is reported, and jobs stay *undetermined* | REQ-112, 131 |
| REQ-242 | **Other rules, not only other numbers.** The main conclusions are repeated with a second rule for pay and a second rule for prices. If one changes, the result says that it depends on the rule. The formula for pay is written before the epic starts | REQ-87 |
| REQ-243 | **The direction is not built in.** Over all settings, less work and more work do not move unemployment to the same side in more than 20% of them | REQ-77 |
| REQ-244 | **The conclusion is written before the runs,** and so is what the user expects. Afterwards it is reported how often it held, and how many settings were thrown out because the economy did not settle | REQ-89, 92, 94 |
| REQ-245 | **The headline** is a sentence "yes if ..., no if ...", with the guess and its value. Beside it stands which fact to look for in the real world | REQ-132 |

**Not here:** switching off one loop of the model at a time (REQ-99, epic 7), and testing how well a help works (epic 5).

### Epic 5. What helps?

**Intent.** When we know who is hurt, we can ask what would help. The first help is teaching people a new profession. Against doing nothing, almost any help looks good, because money was spent. So it is always compared also with giving people the same money, and with spending it on goods. How well training works is our guess, so we always look at a weaker version too. The result says who gains, who gains less because of it, what it costs and who pays. The tool does not choose: it shows the price of each choice. With this epic the first version is complete.

| ID | When the epic is finished | Rules |
|---|---|---|
| REQ-219 | **A help is added by the user** to a change, in the same file. Without one the government does nothing new. A help of size zero gives exactly the run without it | REQ-69, 73, 115 |
| REQ-220 | **Learning a new profession** is described by: when it begins and ends, after how many months without work it is offered, how much shorter training becomes, how many fewer fail, what a month costs, and how it is paid | REQ-116; [input model](input_model.md), section 5 |
| REQ-221 | **Always also half as good:** half of the time saved, and half of the failures avoided | REQ-116 |
| REQ-222 | **Always beside the same money given to people** who are out of work and not in training | REQ-117 |
| REQ-223 | **Always beside the same money spent on goods,** with no training. So one sees how much of the effect is only the spending | REQ-117 |
| REQ-224 | **The same money is the same.** A test checks, for each month and on both sheets, that the three cost the same to the last unit. In our trial this was wrong on sheet 2, and nobody saw it | REQ-97, 116, 117 |
| REQ-225 | **Paid in two ways:** by debt, and by higher taxes at once. If the order of the helps changes, the result says that it depends on how they are paid | REQ-115 |
| REQ-226 | **The bill:** what was paid, and the government's debt against doing nothing, after 10 and after 20 years | REQ-115 |
| REQ-227 | **Who gains and who gains less,** against doing nothing: each kind of family, and the poor families. If a group gains less because of the help, it is named beside the result | REQ-115, 154 |
| REQ-228 | **One table for each sheet,** with a column for each option. *Doing nothing* is shown against *no change*, and each help against *doing nothing*, over years 0 to 5, 5 to 10 and 10 to 20, with the three words of REQ-217 | REQ-115, 169, 170 |
| REQ-229 | **The title says only what also holds when the help is half as good,** and on both sheets. No option is marked as the best | REQ-116, 169 |
| REQ-246 | **How sure are we of the help?** How well it works, and the strongest guesses of epic 4, are moved from low to high. The result names the value at which the help stops being better than the same money | REQ-93, 116, 132 |
| REQ-230 | **Compared with the core example.** Where its table of 96 runs shows a clear difference in jobs, this program gives the same direction. If not, both are examined. This is done with the settings of the two sheets, before any repair of epic 4 | REQ-76 |
| REQ-247 | **Anyone can use the first version.** On a clean computer, somebody installs it by following a short guide, runs the ready example, changes one number and runs again. The guide also says what the tool cannot tell | REQ-1, 7; section 0 |

**Not here:** other kinds of help, also the higher benefit that the input model mentions; a training firm with teachers; and help together with a new product.

### Epic 6. See it

**Intent.** Until now the answers are tables, plain charts and a command in the terminal. Here they become the screens that we designed (1.13 and 1.13a), so that somebody who knows no economics can ask a question, guess the answer, see what happened to people, and understand how far to believe it. The screens add no economics of their own: everything they show could also be read in the files.

### Epic 7. AI across many industries

**Intent.** This epic leads to the question that started the project: "will AI do ...?" AI does not reach one product at one moment. It reaches many industries, each at its own pace, and only as far as it is worth it. So we build an economy with more than two products, and changes that touch many of them, each in its own way. The model still does not know the word AI: an invention of another kind would use the same form. Each answer says that no new work and no payment abroad were assumed, because those come next.

### Epic 8. New products and professions

**Intent.** A change does not only take work away. New products appear, and with them work that asks for skills nobody has yet; and people in an old profession learn to do their work in a new way. Whether that happens is a guess of the user and never a result of the model. What the model can show is what follows: who learns the new work, how long it takes, and whether people spend more or only spend differently. So each result stands beside the same change without the new product.

### Epic 9. Trade, and AI from abroad

**Intent.** AI has a price, and the money for it may leave the country. Then a saving at home is partly an income somewhere else, and comes back only if other countries buy from us. We add one simple "abroad" that buys and sells, an exchange rate, and a price for the new technology. Each result stands beside the same technology made at home, so that one sees what the payment abroad changes.

### Epic 10. What families fall back on

**Intent.** Two families lose the same job. One has a pension, savings and no debt, and the other has a loan to repay. This difference was the first idea of the project, and until now the model knows only savings and the help of the government. We add loans of families, caution in bad times, and a full life with births, old age and pensions. These parts can make a bad time longer or shorter, so they come before real data: otherwise the numbers of a real country would hide that they are missing.

### Epic 11. A real economy

**Intent.** The same model is filled with the numbers of a real country, for example Israel. Nobody types them one by one: research fills them in automatically, each with its source, and the user can change any of them by hand. Numbers from different sources do not fit together, so the tool has to make them fit and show what it moved. Then we hold the model against years that have already passed. If it does not match them, that is reported, and it limits what the tool may say. Even if it does match, it does not forecast. It says which conditions lead to which result, now in an economy that one recognizes.

### Epic 12. A fuller life

**Intent.** The parts of life that are still missing come in one at a time: homes and rent, education, trade in shares, the central bank's rule, and compulsory service. Each one joins only if it could turn an answer around, and we check what it changed before the next one enters. The aim is not a complete copy of the world. It is to learn which of these parts really matter for who is hurt and who recovers.

## 1. Full spec

> **The core is APPROVED by the owner (2027-01-02); the rest is a DRAFT.** Values marked `ASSUMPTION` and sentences marked as Claude's proposal were approved as a starting point, not as facts. Built on the approved [data model](data_model.md), which defines every element and field; they are not repeated here.
>
> **About the formulas.** They are deliberately simple and all are `ASSUMPTION`: reasonable first rules of a kind used in agent-based models, not yet checked
> against a source. Each has a number that can be changed. Capital letters in `<...>` are settings.

### 1.1 Using the simulator

A requirement's number is only its name. Numbers never change, so they do not run in order.

| ID | Requirement |
|---|---|
| REQ-1 | The user describes an economy in a text file: skills, professions, population groups, products, public services, government, bank and ownership. No change to the program is needed. The form of everything the user writes is the [input model](input_model.md) *(draft)* |
| REQ-2 | The user describes changes in a separate file, the scenario, so the same economy can meet different changes. A third file says how to run, and a library holds new professions and products to choose from |
| REQ-3 | A run takes an economy, zero or more changes, a number of months and the seeds (REQ-88), and produces results |
| REQ-4 | A run with a change is always compared with the same run without it, using the same seeds |
| REQ-5 | Options can be switched on and off one by one: caution, passing of time for people, education, homes and rent, loans of households, trade in homes, trade in shares, outside world, the central bank's rule, compulsory service, people who stop looking for work (REQ-32), and firms that use more people when pay falls (REQ-49). Which are off in the core is in 1.10a. With passing of time off nobody ages, enters work or retires, and there are no retired people and no pensions |
| REQ-6 | A wrong description is refused before the run starts, with a message saying what and where: shares that do not add up, an unknown profession, a need that no product serves |
| REQ-7 | Every setting has a name, unit, value, allowed range and source, or is marked `ASSUMPTION` |
| REQ-8 | **Units are fixed in one table** (data model, section 2a): work, money, goods, rates, and how each is rounded |
| REQ-118 | **Any number of skills, professions, groups, products and drivers** (owner). No limit is written in the program; only the time to calculate grows |
| REQ-119 | A cause can be written as a number, as a trend, or as a table of months (owner). A result never has a trend; real numbers of a result are compared with what comes out |
| REQ-120 | A guess can be written with a low, an expected and a high value (owner asked for defaults). **Only numbers written with three values are varied,** and settings by their range in 1.14. A number can carry its source. Each result names the guesses that matter most, by how far they move the tests of REQ-86 |

### 1.2 Creating the starting economy

| ID | Requirement |
|---|---|
| REQ-10 | Create the people and households from the population description, using the matching table. The number of people in each profession comes out as requested. Each child is linked to its parents, also after leaving home. The user also gives **family statistics** (data model): who lives alone, who lives with whom, and how many children families have. With passing of time on, the two adults of a couple are close in age, and a child was born when its parents were between `<ADULT AGE>` and 45. Shares become whole people by the largest remainder. Ages are spread evenly in each profession |
| REQ-11 | Draw personal numbers from distributions the user gives. *Average and spread* means a normal distribution (the spread is its standard deviation), cut at the allowed limits; *from ... to ...* means all values are equally likely |
| REQ-12 | Divide shares in firms between households by one concentration number `c` from 0 to 1: a fifth of the households, drawn at random, own together `0.2 + 0.8 * c`, in equal parts, and the others the rest in equal parts. The core example uses 60%, which is `c` = 0.5. By default one household in ten starts **close to the edge**: those with the lowest sum of the levels of the two adults, with three children, no savings, no shares, and a tendency to spend of 0.95. Without such families hardship cannot be seen |
| REQ-13 | **Find the start** by the nine steps of the data model, section 5a. The user gives the starting unemployment, `<START UNEMPLOYMENT>`; the model calculates from it how many open jobs there are. Then the economy with single people runs on with no change until it has **settled**: the limits of REQ-74, for the average of 30 seeds, over 120 months. If not within 600 months, stop and name what moves. A settled economy is saved and used again for every change, as long as the files, settings, population seed and program version are the same. *(An earlier version with single people but without luck was dropped: it was never tried, and nothing needed it)* |
| REQ-14 | Give each person a learning ability and an education. By default they are independent of family and wealth; links are settings |
| REQ-15 | Time passes (can be switched off): people age; at `<ADULT AGE>` a child becomes an adult and chooses a profession whose skills and education it can reach, with a chance in proportion to `exp(<CHOICE SHARPNESS> * value / average value)`, where value is `move` of REQ-33 with nothing to go back to. Entrants choose one after another and the counts are updated, so not everybody runs to the same place |
| REQ-16 | A new adult leaves home and is a household of its own. It stays single for good with the single share of its profession. Otherwise it waits, and each month people who wait, **from different families**, are paired with a chance in proportion to the pair shares of the matching table. The two households become one, with everything they own and owe |
| REQ-17 | **Births keep the population steady** (owner's decision). Each month: working-age adults at the start / `<WORKING LIFE>` in months, with the fraction carried to the next month. The number of children at the start is this number × `<ADULT AGE>` in months, their ages spread evenly. So as many enter work as retire. **Who gets the child:** each couple, and each single adult, draws once how many children it wants, from the family statistics; a birth goes to a household with an adult aged up to 45, with a chance in proportion to the children it still wants, or to any such household if none wants more. **The shares must fit a steady population:** with many people alone, couples need more than two children on average. So the share of families with `k` children is multiplied by `x^k`, with the one `x` that gives the average needed, and the user sees both his shares and those used. If no `x` can do it, the description is refused. With passing of time off nobody is born, and the user's numbers are used as they are |
| REQ-18 | Retirement **by age**: at `<ADULT AGE>` + `<WORKING LIFE>`, whatever the profession. Work stops and the pension begins |
| REQ-19 | Death: **none before retirement** (owner's decision: it is rare, and happens with and without the change). A change can still remove people of any age, for example an epidemic. After retirement, the chance each month is `1 / months left until the highest age`, where the highest age is retirement + 2 × `<YEARS AFTER WORK>`. So it grows with age, and the average is `<YEARS AFTER WORK>` years of pension. What is left goes as in the data model, section 7 |

### 1.3 Households

| ID | Requirement | Rule |
|---|---|---|
| REQ-20 | Income goes to the household's wallet | Adults' wages after tax and pension part, plus welfare and pensions of this month, plus dividends, rent and interest **received last month**, after tax. This is the only definition of income. Everything from assets is taxed when it is received, and cannot be spent or counted before the next month. In the core there is no pension part |
| REQ-21 | Wanted spending | `surplus = income - needs - loans due`. `extras = use of savings * savings + tendency * surplus` when the surplus is not negative, and `use of savings * savings + surplus` when it is; never below 0. `savings` here leaves out what was already counted as income. Wanted spending = needs + extras. With `<RICHER SAVE MORE>`, `tendency` is divided by `1 + <RICHER SAVE MORE> * surplus / needs`. Loans are subtracted **once**, here. **A second rule for savings** (REQ-130): `wanted savings = (1 - tendency) * part / use of savings * income`, where `part` is the surplus of all households divided by their income at the start; `extras = surplus - use of savings * (wanted savings - savings)`, never below 0. So people aim at a fixed number of months of income. Both rules give the same start |
| REQ-22 | Caution, optional | The part above needs is multiplied by `max(0, 1 - caution * worry)`. Worry counts only what savings cannot cover |
| REQ-23 | Short of money | Step 7 of the month, before anything is bought: the list of the data model is followed line by line, one round over all households per line, and the money arrives at once. Needs are cut only by who is still short at the end of the list. In the core the list is short: extras, savings, needs |
| REQ-24 | Choosing products | For each product: the need, `necessity * normal amount` in units, is bought first. What is left buys extras in the proportions `(1 - necessity) * normal amount * (price / first price)^(-<reaction to price>)`, in units. Extras may go above the normal amount. A new product takes its share of the extras first, by REQ-114, and the others divide the rest in this way |
| REQ-26 | Necessity scale | Every product has a necessity from 0 (luxury) to 1 (necessity). When even the needs cannot be paid, the least necessary is given up first |
| REQ-28 | Loans in the budget | For households; firms follow REQ-50. `payment = interest of the month + loan left / months left`, paid after needs and before extras. A new loan has `<LOAN TERM>` months. Interest on a loan is paid **only** here, and what is not paid is added to the loan. Each loan is a record of its own with a purpose. After `<MISSED LIMIT>` missed payments the loan is treated as unpaid. In the core households have no loans, so `loans due` is 0 |
| REQ-29 | Education | Schooling is a product, by default with necessity 1 for children. Each month at school adds up to 1/12 of a year, in proportion to what is bought; formulas in the data model |
| REQ-27 | Needs are quantities | The cost of needs is calculated at this month's prices, so a more expensive necessity raises it. The owner of a home pays its repair together with the needs: `<HOME WEAR>` of the home's size, in units of the product homes are made of |
| REQ-25 | Hardship is counted | A household is counted as in hardship in a month in which it misses **more than 5%** of its needs (`ASSUMPTION`), and how much is missing is shown beside it. Otherwise a family that lacks one coin counts like a hungry one. It does not matter whether money or goods were missing. Shown also at 2% and 10%, so that the limit does not decide the answer |

### 1.4 Work

| ID | Requirement | Rule |
|---|---|---|
| REQ-30 | How much work is needed | The production the firm plans and its machines allow (REQ-41) × work per unit for each profession. Work is counted in *beginner months*: one month of one beginner. People cover it according to their level (REQ-38) |
| REQ-31 | Fewer or more jobs | By firm and profession. The firm moves towards the work it needs. First it does not replace people who leave. Then it dismisses at random, without regard to experience, at most `<MAX SHARE>` of the jobs it had **in that profession** at the beginning of the month and at least one person. The one exception is REQ-124. Working hours stay full. **From work to people:** the firm dismisses one person after another, as long as the work of those who stay still covers what it needs; if the person drawn cannot be spared, dismissals end for this month. People missing = work missing / average level of its people in that profession, rounded to the nearest whole number. It advertises `people missing / share filled`, rounded up, at most `<ADVERT CAP>` times the people missing, and stops hiring when the work is covered. `Share filled` moves each month a fifth of the way to last month's filled / advertised, where *filled* counts every advertised job for which at least one suitable person applied, also when the firm no longer needed to hire, and is at least 0.05 |
| REQ-37 | Normal movement | Each month a share `<QUIT RATE> * (<QUIT FLOOR> + (1 - <QUIT FLOOR>) * min(1.5, tightness / starting tightness))` leave their job. **Tightness** = open jobs / (open jobs + people looking at the moment of applying), by profession, between 0 and 1; when there are neither, it keeps its last value. Who has the skills of several professions is counted in each, in parts that add up to one. The floor is needed: without it fewer openings mean fewer leavers, and hiring can stop for good. Why each person left is recorded: chose to, was dismissed, or retired |
| REQ-38 | Experience | `level = 1 + min(1, experience in this profession / working life)`. Wage = going wage × level, and work done = level. At the start the ages of adults are spread evenly over working life in every profession, and experience = years since `<ADULT AGE>`, so experience is spread evenly and nobody has more of it than their age allows. Experience grows by one month for each month of work, and never above the years since `<ADULT AGE>`. At the start everybody is at that limit, so with passing of time off only people who moved gain experience. In a new profession, years count by how close the skills are (M32). Coming back to an old one keeps its experience |
| REQ-32 | Applying | Each person looking, also who left or was dismissed in this month, sends one application a month, to an advertised job in a profession they have the skills for, with a chance in proportion to the wage they would get. The person suits the job with the chance `<MATCH CHANCE>`. Among those who suit it one is chosen at random. Option, **off in the core**: after `<GIVE UP>` months a person stops looking. It is off because people who stop looking make a slump look healthy again, and then wages rise without new jobs. With the option on, such a person looks again in a month in which the household is short of money or tightness is above its starting level |
| REQ-33 | Deciding to retrain | After `<PATIENCE>` months without work. For each profession, over the last 12 months: `find` = hired / (looking, added up over the 12 months, + in training for it + 1), `lose` = left / employed, `share = find / (find + lose)`. `value over M months = benefit * min(w, benefit months left) + (M - w) * share * wage`, where `w = min(M, 1 / find)` is the expected wait, and the wage is after tax and for the level the person would have. With `L` months left to work and `T` in training: `stay = value here over L`; `move = benefit * min(T, benefit months left) + success * value there over (L - T) + (1 - success) * value here over (L - T) - cost`. The benefit that is really paid during training is longer (REQ-39), but it does not count as a reason to train. They go to the best one if `T < L`, if `move / stay` is above 1 **and above what it was at the start** (otherwise people would move in calm times because wages differ), and if nobody else in the household is in training. The number in training is updated after each decision |
| REQ-39 | Benefit while retraining | A setting, on by default: a person who retrains keeps the unemployment benefit **until the training ends**, also beyond its normal months. With it off, people without savings cannot retrain, and the result must say so |
| REQ-34 | Cost of a move | From the movement table, or from missing skills: `time = <MONTHS PER SKILL> * missing skill / adaptability`, `cost = <TRAINING COST> * missing skill * average going wage`, `success = 1 - <FAIL RATE> * missing skill / (2 * adaptability)`, kept between 0 and 1. Missing skill is the sum over the skills asked for, and `years kept` of M32 uses `1 - missing skill / sum of all levels the new profession asks for`; after training, also a failed one, months without work start again from 0; adaptability is at least 0.1. **In the core the cost in money is 0**, until there is a product or a service that sells training; only the time counts. Who fails has lost the time and money, and looks for work in the old profession |
| REQ-35 | Wages | For each profession: `change = <WAGE SPEED> * s * (log(smooth) - log(usual))`, where `log(x)` is the natural logarithm of `x / (1 - x)`, that is of open jobs for each person looking, with `x` kept between 0.01 and 0.99, and `s = starting tightness * (1 - starting tightness)`. Within `<WAGE LIMIT>` a month, **the same limit up and down** (owner's decision). Smooth tightness moves each month `<SMOOTHING>` of the way to tightness. `usual` covers 1/`<HABIT>` of the way to `<HOLD> * starting tightness + (1 - <HOLD>) * smooth tightness`. With `<HOLD>` 0 unemployment **can** stay at a new level, which is the normal run. With any value above 0 wages rest only when tightness is back at its start, so the new level is temporary. A new profession starts with the average going wage of the others, and with the average starting tightness of the others, also as its usual level. A wage never falls below `<WAGE FLOOR>` of the average going wage. *(Corrected after the big review: with the plain difference pay could fall by at most about 24%, however long the slump, and rise without such a limit. That was against the owner's decision. Near the start both rules are the same)* |
| REQ-36 | Nobody works more than full time, and nobody has two full jobs | |

### 1.5 Firms

| ID | Requirement | Rule |
|---|---|---|
| REQ-40 | Expected demand | `expected = expected + <DEMAND SPEED> * (last month's demand - expected)`. Demand includes what people wanted, could pay for, and could not get |
| REQ-41 | Production | Plan = expected demand + `<STOCK CORRECTION>` of (wanted stock − stock), where wanted stock = `<WANTED STOCK>` × expected demand. Actual = the smallest of: plan, what the workers can make, what the machines can make, what the materials allow, added over the recipes in use |
| REQ-42 | Price | A result, never set except for its first value: first the margin itself: `margin = (cost + kept saving) * (1 + margin) / cost - 1`, and then `price = cost * (1 + margin + shortage part)` (REQ-47). The shortage part never enters the margin itself. Cost is for one unit at **normal production**: work in the recipe × going wage + materials + wear of the machines, the spare ones included. `Kept saving` is the part of this month's change **of the recipe** that does not reach buyers: `(1 - <COMPETITION>) * (cost of work by the old recipe - by the new one)`, at the same wages. It is negative when a unit needs **more** work, and then the firm carries that part. Every change of the work in a recipe counts, also one the user makes at once. A change in wages or in the price of materials reaches the price in full, because it hits everyone in the industry. **With a driver** (REQ-122) the kept saving is an account for each product: when more of the industry uses it, `(1 - <COMPETITION>) *` the new saving, *after what the driver costs*, goes into the margin and into the account. When fewer use it, the same part of the account leaves the margin. What `<PRESS>` takes from the margin leaves the account too. A change in the price of the driver, at the same use, reaches the price in full. |
| REQ-47 | Margin | Two parts. **The margin itself** is a result with no normal value to return to: it changes by REQ-42, and above its first value + `<ROOM>` it falls by `<PRESS>` of the excess, because others want to enter. **The shortage part** is added to it and is temporary. **Every month it first loses 1/`<FADE>` of itself**, also while goods are missing. Then, with `gap = stock / wanted stock - 1`: below −5% it rises by `<SHORTAGE STEP> * min(1, -gap)`, and above +5% it falls by `<SURPLUS STEP> * min(1, gap)`. So it can never be more than `<SHORTAGE STEP> * <FADE>`, which is 6 points with the first values. The shortage part is limited so that the two together are never below `<LOWEST MARGIN>`. Without the fading, owners gained for ten years from an earthquake, only because of the rule. *(Corrected after the approval of the core: before, it faded only when stock was near normal, and had no limit)* The margin is shown in every result. |
| REQ-43 | Investment | `needed` = machines that expected demand needs. `wanted = needed * (1 + <SPARE>)`. Each month the firm buys `wear + the larger of: <BUILD SPEED> * (wanted - machines), and, when machines < needed, min(<REPAIR SPEED> * (needed - machines), <GROWTH LIMIT> * machines)`, and never less than 0. So an industry can also shrink quietly. A firm with a new product follows other rules in its first 5 years ([rules](extensions.md)) |
| REQ-44 | Profit | Defined in the data model, section 5. After tax `<PAYOUT>` of the profit is paid to the owners, never below 0, and a tenth of the cash above `<CASH BUFFER>` months of costs (wages and materials). The cash is counted **after** the payments of the month and before this payout. While more than 2% of the needed machines are missing, **no share of the profit is paid**, and only a tenth of the cash above the buffer **and above the price of all missing machines**. *(Corrected after the approval of the core.)* For a young firm, needed = what its people can use (REQ-114). A loss is kept and lowers the tax of later months |
| REQ-45 | New capacity and new products | Capacity grows by REQ-43, whenever demand needs it; **no high margin is required**. A high margin attracts others, and that is `<PRESS>` in REQ-47. Paid from cash, then by a loan. What is still missing is **in the core simply not bought**. Later it comes from the owners: the firm first stops paying out, and then issues new shares to its present owners in proportion, at the price of the machines, **before** the machines are bought; what owners cannot pay is not bought. A product nobody makes yet starts through a change (REQ-114); its first margin is the average of all industries, and its first owners are those who pay for it ([rules](extensions.md)) |
| REQ-46 | Shrinking | In step 4 the firm counts the cash it has and can borrow. It dismisses at once the people whose wage it could not pay, before they work, so wages are never left unpaid. What it cannot carry is closed, and the rest stays responsible for the debt (data model, section 7). In the core nothing else is closed: machines that are not replaced wear out |
| REQ-48 | New technology | A new recipe, used automatically along a curve, or only if the firm finds it cheaper; the user chooses. The old recipe goes on until the new one has people. A new recipe only changes the work (and machines and materials) needed for one unit. **It never raises pay directly**: pay moves only by REQ-35 |
| REQ-49 | Firms that use more or fewer people when pay changes, optional | **Off in the core.** Rule, not tried: each product has a factor for work, 1 at the start. Each month it moves 1% of the way to `((pay / price of machines) / (the same at the start)) ^ (-<SWITCHING>)`. Work for one unit is multiplied by it, machines are divided by it. `<SWITCHING>` is 0 in the core. **It can lower or raise the number of jobs:** when prices fall more than pay, people become dearer than machines. It must be slow, or it swings together with pay |

### 1.6 Bank, government, pension fund, central bank, outside world

| ID | Requirement | Rule |
|---|---|---|
| REQ-50 | Loans | Firms carry a normal loan that they keep renewing: `<LOAN SHARE>` of the value of their machines, reached 1/24 of the way each month. So the bank has work and capital in calm times too. In step 4 a firm borrows `wages + materials + machines - cash`, when that is more than 0; the same 1/24 a month brings it back later. Households ask in step 7. For a firm, payments are interest and repayment of the month, and income is last month's sales. Given if the payments stay below `<DEBT SERVICE LIMIT>` of income, **counting for a household only income that lasts at least a year**, and only if the bank's capital stays above `<BANK MINIMUM>` of its loans. For a firm with a new product only the second condition counts in its first 5 years, because it has no sales yet. *(The test programs used only the second condition for all firms. In the changes of the core the first was never reached.)* Government debt is bought by the bank without a limit in stage 1. **In the core the bank does not lend to households** (owner's decision): loans for daily needs hide hardship for years. Loans of households return together with homes, and then a loan for daily needs is an option |
| REQ-51 | Unpaid loans | The bank takes the loss from its own capital |
| REQ-110 | The bank pays out | All its profit after tax and losses, plus a tenth of its capital above `<BANK MINIMUM> + <BANK TARGET>` of its loans, never below 0 |
| REQ-52 | Taxes | Four rates. **Wages:** on the whole wage; welfare and pensions are not taxed. **Profits:** of firms and the bank. **Purchases:** on goods households buy, home repairs included; not on rent, and not on what the government or firms buy. **Income from assets:** dividends, rent and interest of households. `Needs` always include the tax on purchases |
| REQ-53 | Welfare | A list of general rules: condition, amount, duration. Three are given at the start, each with its number in 1.14: unemployment benefit, child allowance, and income support up to a line. **How much hardship there is depends directly on them,** so a result about hardship is always shown for several values |
| REQ-54 | Government debt | `target = starting rate * (1 + <DEBT STRENGTH> * (debt - goal) / goal)` for the taxes the user lists, by default all four alike, kept between 0 and 0.7. Each month the rate covers `<TAX SPEED>` of the way. The goal is a **fixed** amount of money. Policy option, off by default: `goal` grows each month by `<PRICE PULL> * (1 - price level / starting price level)`, the bracket kept between −1 and 1, which brings the price level back with new government debt. The user's rate is a cause; the rate really paid is a result. A start with a debt of 0 or less is refused, because the rule divides by it. Every result says that tax rates follow the debt, and shows the debt against its goal. |
| REQ-55 | Pension fund | `<PENSION PART>` of each wage goes to the adult's own account. The fund holds shares and deposits, and every account gains and loses with them. In retirement an account pays itself out evenly over the expected months left (half of the months to the highest age). The fund keeps `<FUND CASH>` months of pensions as deposits. If that is not enough, all pensions of the month are paid in the same proportion, the rest stays in the account, and income support covers the household |
| REQ-56 | Interest rates | Yearly, divided by 12. Base rate: fixed at `<BASE RATE>`, or with the central bank's rule on, `<BASE RATE> + <RATE STRENGTH> * price rise in the last 12 months`, never below 0. Government debt, reserves and central bank loans pay the base rate; loans pay `<LOAN SPREAD>` more; deposits pay `<DEPOSIT SPREAD>` less, never below 0. Paid in step 6, except interest on loans, which is in the loan payment (REQ-28). In stage 1 the rate acts only through these payments |
| REQ-57 | Outside world, optional | Small: one "abroad" that only trades (owner agreed). It buys more of our products when they are cheaper than abroad, and sells at its own prices. At the start exports pay for imports. An **exchange rate** moves slowly against the gap between them and against what we owe abroad. AI from abroad is an ordinary import. Formulas in the [input model](input_model.md), section 3. Later it may own shares. At least one export is above 0 at the start. Every result with trade is shown for three speeds of the exchange rate; if they disagree, it is undetermined. |
| REQ-58 | Government as buyer and employer | In the core it buys fixed amounts of each product and employs fixed numbers in each profession, set by the user. Later also by a **fixed rule for each public service** (owner): work and purchases for each person served, for example teachers for each child, with a trend the user gives ([input model](input_model.md)). They do not react by themselves. It pays its share of needs (M7). **Fixed amounts** means fixed units, or fixed money (REQ-130); neither is a reaction. |
| REQ-69 | The government does not react | In every normal run its welfare rules, purchases and jobs follow the rules they had before the change (for example, teachers for each child); only its tax rates move, by REQ-54. Any other action of the government, or of the central bank, is a change that the user adds, and the result says so. A test compares them before and after the change |
| REQ-59 | Compulsory service, optional | A share of new adults serves `<SERVICE MONTHS>` at a fixed pay before entering work |

### 1.7 The change

| ID | Requirement |
|---|---|
| REQ-60 | A change has: what, for whom, how much, start, speed, and whether it lasts. "For whom" can be all, an industry, a public service, a profession or a population group. The list of causes is in the data model, and includes how much households spend. **A change of taste** moves money between products inside the extras, one for one at starting prices; needs stay as they were. Changing what people need is another change, and is said separately. All changes are written as drivers (REQ-121) |
| REQ-61 | A change can touch only a cause. Trying to change a result, such as unemployment, is refused |
| REQ-62 | Several changes can run together |
| REQ-63 | A future profession can be in the economy from the beginning with no demand, and become needed through a change: a new recipe of an old product, or a new product (REQ-114) |
| REQ-114 | **New products that need updated skills** (owner's requirement). A change can contain a new product, as an **assumption of the user**: when it appears, which share of the extras goes to it and how much of that is new spending (`<NEW MONEY>`), the work, materials and machines for one unit, and the professions it needs. Such a profession is either new, or an existing one with **updated skills**: the same skills at other levels, or with a skill that nobody has yet. Who already has most of them needs little training (REQ-34). Until enough people have learned, the product is made only as far as people allow. In the first version nobody *needs* a new product: its necessity is 0. The screen always shows the same change **without** the new product beside it, because whether new products come is a guess and not a result, **and also the same extra spending without a new product**, because the spending may be what decides. The rules, and a first test, are in [New products, and policies](extensions.md) *(adopted by the owner)* |
| REQ-115 | **Comparing policies** (owner's requirement): a policy is an action of the government or of others that the user adds to a change. The same change is run, with the same luck, (a) without any action, (b) with the policy, (c) with other policies. Shown for each: the three tests of REQ-86, who gains and who loses against doing nothing, **what it costs** and who pays through taxes, and after how long it helps. A policy is never free: its money goes to somebody and comes from somebody. **The bill does not stop at the reading date:** the debt of the government against doing nothing is part of the cost, and everything is read again after 20 years. Each policy is also run **paid by taxes at once**: each month the tax on pay is higher by last month's cost of the policy divided by last month's pay of all people; if the order of the policies changes, it depends on how they are paid, and the result says so. |
| REQ-116 | First policy: **investing in reskilling.** The user sets how much shorter training becomes, how many more succeed, after how many months without work it is offered, what one month of training costs, and who pays. How effective training is **is a guess of the user**, so the result is always shown for at least two, *as written* and *half as good* (half of the time saved, half of the failures avoided), and a title may say only what holds for both. **What a policy costs is an amount of money,** also when the government buys for fixed money; in the first test this was wrong on sheet 2. Until there is a training firm, the money buys product Y. Next policies: a higher or longer benefit, support for the poorest, a tax cut, public jobs |
| REQ-117 | A policy is always compared also with **giving people the same money** directly. The same amount, in the same month, in equal parts to people out of work and not in training, without tax. **And with spending the same money on goods** (product Y): otherwise the effect of more spending is taken for the effect of the policy. In the first test most of the early gain on sheet 1 was spending. Otherwise every policy looks good against doing nothing |

**Drivers, new skills and groups.** Asked for by the owner on 2027-01-02. The rules are in the [input model](input_model.md): a draft, not reviewed and not tried.

| ID | Requirement |
|---|---|
| REQ-121 | **Drivers.** What affects the economy from outside is a driver, with a name and a list of effects. AI is one of them, with nothing special. An effect may touch any cause in the list of the data model, for everybody, an industry, a public service, a profession or a group; a price abroad is a cause too. Results (our prices, pay, jobs) are never effects; they follow. Two drivers on the same work multiply: `work = old work * (1 - first saving) * (1 - second saving)` |
| REQ-122 | **Adoption.** For each product or public service the user gives when it starts, how many years it takes, how far it goes and how large the effect is. An industry uses the driver only as far as it is worth its price, and never faster than its pace. This replaces the two modes of REQ-48 when a driver brings the new recipe. Those who gain most join first, and the saving counts what **they** gain. A driver with a price that saves nothing is not used. |
| REQ-123 | **The supplier of AI can be abroad,** and then AI is only a cost (owner), an ordinary import. What a firm pays for it is part of its cost, its profit, its cash buffer and the loan of step 4, like materials. The money leaves the country and comes back only through exports (REQ-57). By default AI makes the same products cheaper abroad too, by the same part: otherwise a technology of the whole world would look like an export success of one country. Each result is shown beside the same driver supplied at home |
| REQ-124 | **The same work with new skills** (owner's example: teachers). People learn while working. **The user enters the share who do not manage**, with a low and a high; those with the lowest adaptability fail first. They are dismissed evenly over the time of the move, and people with the skills are hired. This is the only exception to random dismissal (REQ-31), and older people fail more often, because adaptability falls with age |
| REQ-125 | **Skills differ in how hard they are to get** (owner): each has years to learn, and if wanted a learning ability it asks for. The time of a move is the sum over the missing skills. This replaces the one setting `<MONTHS PER SKILL>` for skills that have years |
| REQ-126 | **Population groups** (owner): the population is made of groups with attributes: professions, adults who do not look for work, education, families, who lives with whom, tendency to spend, ownership. The model never reads a group's name. Learning ability has the same spread in every group. *Late in the order of 1.10a.* |
| REQ-127 | **A library of imaginary new professions and products** (owner), also when the rest of the economy is real. A product can be of fully human value: AI does not affect it. *Late in the order of 1.10a; until then new professions are written in the scenario.* |
| REQ-128 | The population is steady (REQ-17), or the user gives **births for each adult as a number over time** (owner: the number of teachers follows the number of children). The start uses its first value. Then what the government buys and employs, and the goal of its debt, are for each person. A start that is already growing is not supported yet (Q24) |
| REQ-129 | **People are replaced** (owner asked; all ten reviewers agreed). The simple form of ageing, switched on before any conclusion is drawn: people age; who reaches the end of working life is replaced in the same household by a new adult of `<ADULT AGE>`, with no experience and a learning ability of its own, who chooses a profession by REQ-15 and looks for work. It has no unemployment benefit before its first job. **Families close to the edge** are here drawn at random and have five dependants, not three, because the young couples of REQ-12 slowly stop being poor. It happens at the end of the month, after step 12. The partner stays; couples are not matched again, and children do not age. The start does not count these people, so the first years settle a little. It is an option of REQ-5, on from the first conclusion. No pensions, births or deaths. The full passing of time (REQ-15 to 19) replaces it later |
| REQ-134 | **Files.** Each file says the version of its form. Unknown fields and a field written twice are refused. Older files are brought to the new form by small programs that are tested. Files are first turned into two things: causes, with a value for each month, and the first state. The engine reads only these |

### 1.7a Months, shortage, homes and shares

| ID | Requirement |
|---|---|
| REQ-64 | Every month follows the twelve steps of the data model, section 6, and each rule runs only in its step |
| REQ-65 | When goods are short, needs are served first, then all others in the same proportion, including machines for firms. If even the needs cannot be served, all get the same proportion of theirs. Needs not covered because there were no goods are hardship too. Money that could not be spent stays in the wallet; only what was meant for a **new** product goes to the other products instead, except the new money |
| REQ-66 | Homes: each month the price moves by at most `<HOME STEP>`, up when more households want to buy than to sell. A household buys at most one home a month; it rents, and can pay `<FIRST PART>` of the price from savings, and the bank lends the rest. Who sells: who is short (step 7), and heirs who already have a home. When more is offered than wanted, sellers are chosen at random. Rent follows the price, 1/24 of the way a month. Homes wear and are repaired. **Switched off at the start** |
| REQ-67 | Shares: the price is `<YEARS OF PROFIT>` × the average yearly profit of the last 3 years per share, never below 0, and 1% lower each month in which not all were bought. Who buys: households with half of their savings above `<SPARE MONEY>` months of needs, and the pension fund with what it holds above `<FUND CASH>`. When more is offered than wanted, everyone sells the same proportion. **Switched off at the start** |
| REQ-68 | Trade in homes and in shares can be switched off: then existing ones are not bought or sold, and who is short goes on to the next line of the list. New shares for new machines are still issued |


### 1.7b What influences what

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
    Jobs -->|cost| Price
    Recipe[Change in the recipe] -->|cost, by competition| Price
    Recipe --> Jobs
    Jobs -->|scarce skills| Production
    Price --> Spending
    Sales --> Profit
    Price --> Profit
    Profit -->|dividends| Income
    Sales -->|new capacity, slowly| Production
```

| Loop | How it goes round | Effect |
|---|---|---|
| Spending | Fewer jobs, less income, less spending, fewer sales, fewer jobs | Makes a change bigger |
| Price | Fewer sales, goods left over, lower price, people can buy more | Calms it down |
| Cost | Cheaper to make, lower price if it is passed on, people buy more, more production | Calms it down; depends on competition and the barrier |
| Profit | Higher profit goes to the owners, who spend only part of it. A high margin attracts others, who press it down | Makes a change bigger, until the margin falls |
| New product, when the user adds one | It creates jobs and a new profession. If people buy it instead of other things, jobs are lost there; if they spend more, jobs are added | Either way; `<NEW MONEY>` decides |
| Taxes | Jobs lost, debt above its goal, higher taxes, less spending. And the other way in good times | Holds prices in the long run, but can make a slump deeper |
| Education, slow | A poor household spends less on its children, they can enter fewer professions, and earn less | Makes a change last into the next generation |
| Moving | Jobs lost in one profession, people retrain, shortage elsewhere is filled | Calms it down, slowly |
| Worry, optional | Jobs lost nearby, people spend less before anything happened to them | Makes a change bigger |

Whether the economy settles depends on which loops are stronger. This is why the same change can end well or badly.

### 1.8 What must always be true

| ID | Requirement |
|---|---|
| REQ-70 | **Money balances** every month, to the smallest unit: every row of the flow table and of the balance sheet adds up to zero. If not, the run stops and says where |
| REQ-71 | **Things balance** every month: goods, homes, machines, work and people |
| REQ-72 | The same description and seed give exactly the same result. Each random draw depends on seed, month, person and purpose, so a change does not reshuffle the luck of others. People, firms and alternatives have lasting numbers. A choice between alternatives with different chances takes the largest `u ^ (1 / chance)`, with one draw `u` for each alternative, so a new product or profession does not change the luck of the others. Nothing depends on the order of a list or a file |
| REQ-73 | A change of size zero gives exactly the run without a change |
| REQ-74 | **Stability:** with no change, over 240 months after settling, for the average of 30 seeds: every yearly average stays within 2% of the first, unemployment within 1 point, and production moves less than 2% between its highest and lowest month in any 24 months, so that a hidden cycle is found too. Measured: price level (the cost of a fixed basket, with purchase tax), production, wages by profession, the profit share, debts and savings compared with income, and how concentrated ownership is. **If the normal life has trends, it is tested twice:** with the trends held still, and with them moving for the length of the study. If unemployment in the normal run then moves more than 1 point in 120 months, the description is not stable and no conclusion is given. All limits are `ASSUMPTION` |
| REQ-75 | **Return:** four pushes, each for 3 months: households spend 10% less, 10% more, 3% less, 3% more. Price level, production and wages by profession come within 2% of the run without it, and unemployment within 1 point, within `<RETURN LIMIT>` months, **and stay there for 24 months**. The average of 30 seeds is checked, and each seed by itself for cycles. If not, this is reported as a result. With trade also: our prices abroad 10% lower for 3 months, and the price of a driver 50% higher for 12 months; these must be back within 240 months. **The small push is repeated at the end of each studied change,** with the change still on, because a cycle can appear only there. |
| REQ-76 | The first acceptance test is a **new small example that follows the normal rules**, worked out before any code: [the core example](core.md), once with averages and once with single people. The three families of the walkthrough stay as an explanation, not as a test |
| REQ-113 | The engine can also run with **averages**: one household for each kind (by the professions of its adults, and close to the edge or not), jobs and people with a weight that may be a fraction, and shares instead of chances. It is used only for tests: the calculated start, quiet months, and the first month of a change. Nothing is rounded to whole people, and "at least one person" does not apply |
| REQ-77 | **The rules do not choose the direction.** A change that needs less work and its opposite are both run on the same settings. If at month 120 unemployment moved to the same side for both in more than 20% of the settings, the rules are wrong. Used with drivers that have no price. |
| REQ-78 | **Shapes we expect to see without asking for them.** Before any study, the settled economy is checked for facts known from real economies: unemployment is low when open jobs are many; wages rise more slowly when unemployment is high; when production falls, unemployment rises; long unemployment becomes more common in a slump; wealth is less equal than income. Each fact gets a source before it is used (`UNVERIFIED` now). One that does not appear is reported with every conclusion. Also: over long periods in which each unit needs less and less work, the share of adults with a job does not fall for good (`UNVERIFIED`); see REQ-131.. *Limits and sources are not written yet. They are needed for epic 4; until then the facts are shown and do not decide* |
| REQ-111 | **Can a comparison be trusted?** Checks for "good enough" (section 0), on paired runs. **Dose:** a change twice as large is not milder, in at least 95% of the settings. **Ranking:** if we say that one group, or one change, is hit harder, it is so in at least 80% of the settings; otherwise the answer is "undetermined". **Noise:** the difference is larger than what luck alone makes. **Mirror:** in an economy in which A and B are alike in everything, swapping their names swaps the result. **Averages and single people** point to the same direction. The percentages are proposals. *Dose* is tested on the measure named in the conclusion, by default hardship of all households averaged over 10 years. (Half of the machines destroyed hurts families of B+B less in year 3 than a quarter does, and that is not an error.) |
| REQ-112 | **How many jobs remain is only reported with its conditions.** Saved work leads to lasting job loss with one set of quiet choices, and to little or none with another (REQ-130). The reason is not the technology but whether total spending keeps up. So: both sets are shown; if they disagree, the answer is "undetermined: it depends on whether spending keeps up". **The same for trade:** paying for imports creates work for exports by arithmetic, so those jobs are shown on a line of their own, "work done to pay abroad", beside what families can buy. What may always be reported: who is hit, in what order, by which road, and how it compares with other changes |
| REQ-130 | **Two sets of choices, always both.** *Spending lags:* savings follow the surplus (REQ-21, first rule), the government buys fixed units, `<COMPETITION>` 0.5. *Spending keeps up:* people aim at a fixed number of months of income (second rule), the government buys for fixed money, `<COMPETITION>` 1. Neither is more right, **and they are two cases, not two limits:** single guesses lead outside them, and nothing says that the truth is between them; both start in the same place, and in neither does the government react. Each of the three can also be switched alone. Results in the [core example](core.md), section 6 |
| REQ-131 | **The history test, in both directions.** With no other change, every product needs 1% less work each year for 20 years, and then 2%. Over such long times unemployment did not keep rising or falling. If it moves by more than 2 points **up or down**, the sheet fails at that speed. Result: *spending lags* fails at both (+6 and +9 points: it loses too many jobs). *Spending keeps up* fails at 1% (−3: it gains too many) and is at the limit at 2% (−2). **Speed of a change** = the part of all work in the economy that it saves, for each year while it runs. Our example saves 2.8% a year for 5 years. A sheet that failed at or below that speed is still shown, marked *failed the history test*, with the direction of its error, beside every number of jobs. Then the verdict on jobs is *undetermined*, also if both sheets agree. `<BUILD SPEED>` was chosen so that *keeps up* does not fail at 2%, so that part is fitted and proves nothing. The numbers 1%, 2% and 2 points are `ASSUMPTION` |

**How balance and stability are reached.** They are two different problems (discussed with the owner).

- **Balance is not searched for; it is built in.** Every payment is written on both sides in the ledger, so it balances by construction, like the current at a
  node of a circuit.
- **Stability is calculated, and then tested.** The operating point is calculated (data model, 5a). Then the model runs on with no change, and gets small pushes.
- **If it drifts,** a search may adjust only the **starting values**. Speeds and strengths are never adjusted to make a run look stable, because that would also change the answers; they belong to the
  sensitivity runs.

### 1.9 Results

| ID | Requirement |
|---|---|
| REQ-80 | For the whole economy, every month: unemployment, **share of working-age adults who have a job**, people not looking, people in retraining, people out of work for over 12 months, how people left their jobs, production, prices, wages, profits, all tax rates, government debt |
| REQ-79 | Unemployment = people looking / (people looking + people with a job). One function calculates it, and everything uses it |
| REQ-81 | For people: income, wealth and hardship, by profession, by age, by wealth group, and by the mix of professions in the household |
| REQ-82 | Inequality of income and of wealth |
| REQ-83 | Follow chosen households month by month, as in the walkthrough, to tell their story |
| REQ-84 | Real purchasing power: income / (cost of the needs of one adult at this month's prices, with the tax on purchases) |
| REQ-85 | Save the results with the description, settings, seed and program version that made them |
| REQ-86 | **"Ends well" is defined before the run**, by the user. The default (**agreed by the owner**) has three tests, and **all three** must pass, **in years 5 to 10 and again in years 10 to 20 after the change begins**: hardship is not more than 0.5 points higher than in the run without it; the share of adults who have a job is not more than 1 point lower; the poorest fifth can buy at least as much. The poorest fifth are the 20% of households with the lowest income in the month before the change, and the same households are compared in both runs. Hardship that was there before the change is never counted as its effect. A run lasts at least until then, and every result says how many months after the change it was read. **How it is measured:** the average over all months of the period and over all seeds (REQ-170; until 2027-01-02 it was the last year alone). *Can buy* = the income of the poorest fifth together, divided by the cost of their needs together; 1% lower still passes, because that much is luck. The limit for hardship is shown also at 2% and 10% of the needs. **There are three verdicts:** *ends well*, *does not end well*, and *undetermined*. A test that passes on one sheet and fails on the other makes the verdict undetermined and is named, unless another test fails on both: then it does not end well. Three examples: jobs +1 and −4, the rest passes on both: **undetermined, because of jobs**. Jobs −3 and −4: does not end well. All three pass on both sheets: ends well |
| REQ-132 | **The headline of a result is the guess on which it turns.** For each guess that matters: the value at which the conclusion changes sides, or "does not turn inside its range". How often a conclusion holds over the settings comes second. It is never called a probability, because the ranges are guesses too |
| REQ-133 | Beside each result about who is hurt stands the **simple guess**: the same lost jobs, each counted only as a lost wage, with no reaction of anybody. If the order is the same, the model added nothing to it, and says so. Calculated: for each family, the jobs it lost because of the change (with and without it, same luck) in years 0 to 3, each month counted as its last pay, without benefit, divided by its income before |

### 1.10 Trusting a conclusion

The model has many settings, so almost any result can be produced by choosing them. This chapter exists for that reason.

| ID | Requirement |
|---|---|
| REQ-90 | Every result is a range over many seeds |
| REQ-91 | A sensitivity run changes the settings within their ranges (1.14) and shows which ones move the result most. The ranges are fixed by the owner before the first study, and a change of them is logged |
| REQ-92 | A conclusion is a sentence written **before** the runs, for example "homes with A + A suffer more than homes with A + B". It is reported with how often it holds, in what share of the tested settings, and with how many settings were rejected because the economy did not settle |
| REQ-93 | These settings are always examined, because they can decide the ending by themselves: how far people get used to unemployment (`<HOLD>`, `<HABIT>`), who keeps a saving (`<COMPETITION>`, `<ROOM>`), who owns the firms, the government's rule (`<DEBT STRENGTH>`), when people stop looking (`<GIVE UP>`), how fast prices answer a shortage and calm down (`<SHORTAGE STEP>`, `<FADE>`), and the income support line. With a new product also `<NEW MONEY>`, and with a policy of reskilling also how well it works. Also `<WAGE SPEED>` together with `<HABIT>`; `<BUILD SPEED>`; the necessity and the reaction to price of each product a driver touches; and with trade `<RATE SPEED>`, the reaction to price abroad and the size of trade. The three guesses that matter most are run at their low and high in all combinations |
| REQ-89 | "Settle" is asked of the economy **before** the change, and after a small push (REQ-75). If more than 20% of the tested settings fail there, no conclusion is given, and it is shown where in the range they fail. After a real change the economy does not have to become quiet: "still moving after N months" is itself a result, and is reported |
| REQ-94 | The user writes what they expect before a run, so that a surprise can be recognised |
| REQ-87 | **A conclusion must survive another rule, not only other numbers.** It is repeated with a second wage rule (wages follow prices and the unemployment rate) and a second price rule (a fixed margin). If it changes, it is reported as depending on the rule. *In epic 4.* The formula of the second wage rule is not written yet |
| REQ-88 | The size of a study is planned first. The first one: 60 settings × 10 seeds × with and without the change × both sheets = **2,400 runs**, about 60 hours on one core at the speed of REQ-96. Each policy adds 1,200. The full stability check (REQ-74, 75, with 30 seeds) is made for the chosen setting of each sheet, and for the others with 3 seeds. There are two seeds: the **population seed** creates the people, and the **run seed** the events. The settled start is saved for each setting and population seed. A statement "in at least 95% of the settings" needs at least 60 settings, and every statement shows how many were used. The pushes of REQ-75 come on top. |
| REQ-99 | Each loop of 1.7b can be switched off, to see which one causes a result. *In epic 7.* What stands in the place of each loop is not written yet |

### 1.10a The core (decided)

A small economy with all its numbers is in [the core example](core.md).

Everything above stays in the model. To be able to find a fault, it starts with a core, and the rest is switched on one part at a time, each after the checks of 1.8 pass again.

| In the core | Not in the core, and what stands in its place |
|---|---|
| Households with working-age adults and children, needs, savings, spending profile | Loans of households: none. Caution: off. Retired people and pensions: none |
| Professions, experience, learning ability, the movement table, retraining | Retraining costs **only time**, no money. Education: the same for every adult. New and future professions: none. People who stop looking: off |
| One firm per product, with machines, stock, a normal loan, and owners who receive dividends | Trade in shares and new shares: none |
| The bank, with capital and interest at a fixed base rate | Central bank and reserves: nothing to do |
| Government: taxes, three welfare rules, purchases, jobs | Compulsory service: none |
| | Homes and rent: none. They return together with trade in homes |
| | Passing of time: off in the example. Nobody ages. Who moved to a new profession does gain experience in it |
| | Outside world: none. Firms that use more people when pay falls (REQ-49): off |

Then the rest is switched on, one part at a time. **The order is now that of the [epics](#0a-the-road-twelve-epics)** (2027-01-02), and it replaces the earlier list of nine steps. Which part belongs to which of the later epics is Claude's proposal:

| Epic | Parts that join |
|---|---|
| 1 and 2 | The core of the table above, and the simple changes of REQ-60 |
| 3 | People are replaced (REQ-129), and the history test (REQ-131) |
| 4 | The guesses are tested, and the history test is repaired if possible (1.10); firms that use more or fewer people when pay changes (REQ-49), as a part of that search |
| 5 | Policies, compared with doing nothing and with the same money, to people and on goods (REQ-115 to 117) |
| 6 | No new part of the economy: the screens (1.13) |
| 7 | More than two products; drivers with a pace and without a price (REQ-121, 122); switching off one loop at a time (REQ-99) |
| 8 | New products and professions (REQ-63, 114), skills that differ (REQ-125), the same work with new skills (REQ-124), and the library (REQ-127) |
| 9 | Trade (REQ-57), and then drivers with a price (REQ-123) |
| 10 | Loans of households, caution (REQ-22), and the full passing of time, with pensions, births and deaths (REQ-15 to 19, 55, 128) |
| 11 | Numbers from a program (REQ-159 to 165, 171 to 177), population groups (REQ-126), and public services that follow the population |
| 12 | Homes and rent, education, trade in homes and in shares, the central bank's rule, and compulsory service |

**Changed against the earlier list:** loans, caution and pensions now come before homes and the rest, and before real data. Firms that answer to pay come earlier, as a part of the repair.

**Why people come first.** In the test without retraining, families of A+A could buy 24% less after 10 years in the core, and 5% **more** when people are replaced: young adults simply choose the other profession. And a new profession with far skills was never made in the core without reskilling, and was made when young people could choose it.

**The first useful version** is epics 1 to 5, with a command in the terminal, tables and simple charts. It answers: *"One profession loses 40% of its work in N years. Who is hurt, in what order, by which road, which help is better, and on which guess does that turn?"*

**What the first version contains, and nothing else:**

| In | Requirements |
|---|---|
| The core, and people who are replaced | 1.1 to 1.7 as far as the table above, REQ-129 |
| The change "one product needs less, or more, work of one profession, over N years, for good or for a time". No driver with a price, no adoption. The other changes of the core example are there as tests (REQ-195) | REQ-60 |
| Both sheets, and the history test | REQ-130, 131 |
| Policies: reskilling as written and half as good, the same money to people and on goods, paid by debt or by taxes at once | REQ-115 to 117 |
| Who loses: each kind of family, on average and how many can buy clearly less | REQ-154 |
| The guesses tested, one by one and together; the value at which the answer turns; the repair of the history test; a second rule for pay and for prices | REQ-49, 77, 78, 87, 91 to 93, 132 |
| Who moves and who gets stuck, who receives the saving, and how unequal the result is | REQ-82, 231, 232 |
| Many runs together, and a guide to install and use it | REQ-233, 247 |
| The reading rules | REQ-86, 88, 140, 169, 170 |
| Input from text files, output as tables and plain charts from a command in the terminal | REQ-1, 2, 134 |

**Not in it:** the screens of 1.13 (REQ-135 to 168, except 140 and 154), numbers from a program (REQ-159 to 177, except 169 and 170), switching off single loops (REQ-99), and everything from epic 6 on. So the first version can be planned without them. Only the names of things in the files must be ready for them.

**What the core alone cannot say:** in it nobody enters work and nobody retires. So it is a place to find errors, and **no conclusion is drawn from it alone**.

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
| Random numbers | Calculated from (seed, month, person, purpose) by a hash, without keeping a generator for each person | Same seed, same result, and a fair comparison (REQ-72) |
| Money | **Whole numbers** of 1/10,000, never decimals; goods in whole 1/1,000 of a unit. Rates, wages and prices are decimals and become whole only at the moment of payment (data model, 2a) | Decimal fractions in a computer are rounded, so sums drift. Whole numbers make the balance check exact (REQ-70) |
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
| `settings` | Every setting with its unit, value, range and source |
| `setup` | Reading the files, creating the people, finding the balanced start |
| `report` | The printed start, in words and tables |
| `results` and `charts` | Recording, comparing and drawing |
| `screen` | The Streamlit screen; uses the others, and nothing uses it |

**Not used, on purpose:** a database, or a public web site. The screen (1.13) is a thin layer; the simulation runs without it.
Agent-modelling frameworks such as Mesa are also not used at first: our order of events is our own, and the part such a framework would save is small.
Speed comes second to clarity; if a run is too slow, we measure first and then speed up only the slow part.

| ID | Requirement |
|---|---|
| REQ-95 | The simulation runs without any screen or chart; showing results is separate |
| REQ-96 | 1,000 households over 240 months run in about a minute on an ordinary computer (`ASSUMPTION`), because conclusions need many runs |
| REQ-97 | Money moves only through the ledger, in whole units. An amount is rounded once, to the nearest unit. When an amount is divided, each gets the part rounded down, and the units left go one each to the largest fractions, equal ones by the lower number |
| REQ-98 | A behaviour rule can be exchanged by a setting, without changing the engine. A rule is a function that reads the state and returns what somebody **wants** to do; only the engine and the ledger change the state |

### 1.13 User experience

**Status: closed for now on 2027-01-02, by the owner's mandate; the forms of later parts are drawn when those parts are defined. The owner saw it, and six reviewers from outside read it ([reviews](reviews.md#the-screens-in-the-chosen-style-six-outside-reviewers)). The owner confirmed the largest correction, the upward roll; the corrected screens were not reviewed again.** Two things were decided earlier: the engine is a pure Python library with a terminal command,
and a thin screen sits on top of it, built with **Streamlit** (Python, opens in the browser on the user's own computer).

All screens can be seen in one place, and some of them react: [the whole tool on screens](https://claude.ai/artifact/JBWsgcLbimFFGNKDu2wa2T) (private to the owner until he shares it). The pictures below are the same screens.
**Where their numbers come from:** the throwaway program, with an invented economy, where people are replaced (REQ-129). They are not results to rely on. The screen with five industries is an example of a form and was never run.

The chapter starts with the experience itself. Then come two levels: how the tool is **organized**, and how information is **shown**. What it looks like is in [1.13a](#113a-look-and-feel).

#### The experience in one page

**For whom.** Anyone can use it (owner). Three people are kept in mind, and each screen must work for all three:

| Person | Comes with | Must leave with |
|---|---|---|
| **The curious one** | A question: "will AI take jobs?" No knowledge of economics | An honest answer in a few sentences, and a feeling for who is hurt first |
| **The one who decides** | Two or three ideas for help, for example reskilling | What each one changes, for whom, what it costs, and what is not known |
| **The builder** | An economy of his own, later with real data | Exact numbers, files, and a way to repeat everything |

**The promise:** *you ask a question about an economy, see what happens to people, and know how far to believe it.* It is never "the tool tells you the future".

**The path of feelings.** A run that only shows charts is forgotten. So the experience is built as a small investigation:

| Moment | What the user feels | What the tool does |
|---|---|---|
| 1. A question | "I wonder what happens if…" | Home offers questions, not settings |
| 2. A guess | "I think families in A lose" | Asks for a guess by choosing, before the answer, and keeps it (REQ-141) |
| 3. Waiting | "Is it working?" | Shows the first repeat at once, and fills in the rest |
| 4. The finding | "Oh. That is not what I thought" | One sentence, beside the user's guess |
| 5. Why | "How can that be?" | A chain of events, one leading to the next |
| 6. Faces | "These are people" | Every family is visible, and one can be followed |
| 7. Doubt | "Is it always like this?" | Shows which guess changes the answer |
| 8. A choice | "So what would help?" | Help beside help, and beside the same money |

Doubt comes before choice on purpose: nobody should choose a policy from a result he has not doubted.

#### The first ten minutes

The target below is an `ASSUMPTION` until real people try it.

| Minute | What happens |
|---|---|
| 0 | Home asks "What do you want to find out?" and shows three finished experiments. Nothing has to be installed, read or filled in first |
| 1 | The user opens one and sees a finding, not a chart. He pulls the years once, and everything moves |
| 3 | He presses "change one thing": the sentence of the change, with its blanks. He picks 20% instead of 40% |
| 4 | He writes what he expects, and runs |
| 5 | The finding appears beside his guess |
| 7 | He opens one family and reads its story |
| 10 | He can say in his own words: who was hurt, when, and on what it depends |

There is no tour and no help page to read first. The finished experiments teach by example, and a word that needs explaining is explained where it stands.

#### How it behaves

| Principle | In practice |
|---|---|
| **The answer first, the numbers one step behind** | Each screen has one sentence, one picture, and a way to the exact numbers. Never the other way round |
| **Touch the thing itself** | The years, a number in a sentence, a family: what can be changed is changed where it is seen, not in a separate form |
| **Every move can be undone** | Undo, "back to the original", and a copy of the experiment before a big change. Nothing is lost by trying |
| **Say what is not known, in the same size as what is known** | "Undetermined" is an answer with its own place and its own look, not an error and not small print |
| **No dead ends** | Each screen offers one natural next question |
| **Same place, same meaning** | Steps, years, sets and "no change" do not move or change between screens |
| **Respect** | People who lose work are shown as families with a story, never as a red number, and never as a joke |

**What the user sees when there is nothing to show, or something is wrong:**

| State | What is shown |
|---|---|
| First visit | Three finished experiments and one button |
| Nothing run yet | The empty chart with "no change" already drawn, and "Run" |
| Running | What was asked, the first repeat marked *one run*, and a button to stop. Remaining time only after it was measured |
| Edited after a run | The old result stays, marked *from before your edit*, with "Run again" |
| The economy is not stable | No results. What drifts, since when, and the two settings to look at first |
| The sheets disagree | *Undetermined*, and on what it depends |
| A file is wrong | The line, in words, and the last version that worked |
| The check of money fails | A full stop: no result is shown, and the run is saved for finding the fault |

**Sharing.** The user can save one page: the finding, the picture, the change, on what it turns, and "Invented economy, not a forecast". It is one piece, so the finding cannot be passed on without its conditions. *(Proposed.)*

**How we will know that it works** *(proposed, before the screen is called finished)*. Five people who have not seen it, one at a time, 20 minutes, thinking aloud:

| Task | Passes when |
|---|---|
| "What did the change do?" | 4 of 5 say the finding in their own words, without help |
| "Does the training help for good?" | 4 of 5 say that it depends on how well it works, and name somebody who gains less |
| "What is the dark sheet?" (after rolling it) | 4 of 5 say "the same change under other rules", and nobody says "later" |
| "Who was hurt first?" | 5 of 5 |
| "Will there be fewer jobs in years 5 to 10?" | 4 of 5 say that it is not known, and why |
| "What will happen in the real world?" | Nobody says that the tool predicts it |
| "Try a smaller change" | 4 of 5 do it in two minutes |

#### Level 1: how the tool is organized

**One window, six steps, always in the same order.** A narrow list on the left holds the steps, and the rest of the window is the step. There are no windows over windows, and no page that is reached only from a menu.

![The six steps in three groups: describe, read, decide](images/screen-0-map.png)

| Step | The question it answers | What is on it | The user leaves with |
|---|---|---|---|
| Home | What do I want to find out? | Questions of ordinary people, each a finished experiment. Beside them: build your own, or open files | One question |
| A guess | What do I think? | Two questions, answered by choosing. May be skipped | His own guess |
| 1. World | What world is this, and is it stable? | Dials, four tables (professions, people and families, products, money and rules) and files. Beside them the run with no change | A stable economy |
| 2. Change | What happens to it? | A sentence with blanks, or a table with a row for each effect of a driver, for example AI. A curve of what was asked | A change |
| 3. Trends | What happened, and why? | The main screen: the finding, the two sheets, the years, and a table with both. Behind a button: the chain of events | The finding |
| 4. People | Who was hurt? | Every family as one mark, by group, one sheet at a time, and a table with both. One click opens one family | Faces behind the finding |
| 5. How sure | Can I believe it? | Which guess moves the answer, where it turns, and what holds | What to check in the real world |
| 6. Compare | What helps? | Doing nothing, a policy, the same policy half as good, and the same money given to people or spent on goods (REQ-115 to 117) | A choice, and what it costs |

- **How sure stands before Compare,** because nobody should choose a help from a result he has not doubted.
- **A finished experiment opens at the guess and then at Trends,** in the year that the finding speaks of. World and Change are for those who want to change something.
- **An experiment** is one economy, one change, and its runs. It is the thing that is saved, opened, copied and compared. In files it is the scenario and the runs of the [input model](input_model.md).
- **Steps can be visited in any order.** A step that has nothing to show yet says what is missing and links to it. After an edit in World or Change, the results stay on the screen, marked "from before your edit", until the next run.
- **The number of steps is fixed.** New parts of the model (trade, groups, new products) get a tab in World, a row in Change or a chart in Trends, not a new step.

**Four things are the same on every result screen:**

1. **One time slider.** It moves all charts and the crowd together, and its position is kept when moving between steps. *Play* moves it by itself.
2. **The two sheets** (REQ-130): both sets of choices, one on the other. Where they disagree it says *undetermined*, and on what it turns.
3. **The line at the top:** which change, and "Invented economy, not a forecast". With real data "invented" goes, and "not a forecast" stays (REQ-175).
4. **"No change"** beside every number.

![Home: three questions, and beside them the door to your own economy](images/screen-0-home.png)

Home also says: "This is an invented economy. It cannot tell you about your own job." Somebody who has just lost a job may open this tool, and it must not seem to speak about him.

![The guess, before the answer](images/screen-3-guess.png)

#### Entering data

Nobody should have to type hundreds of numbers. The user starts from something that works, and goes deeper only where it matters. Each level is a tab in World, and all of them change the same economy.

| Level | What the user does | Where |
|---|---|---|
| 1. Pick | Chooses a ready economy that is already stable | Home |
| 2. Dials | Moves a few dials, each of which sets many numbers. Beside each one stands, in words, what it now means | World, *Main dials* |
| 3. Tables | Edits lists like in a spreadsheet | World, four tabs |
| 4. Files | Edits the text, or brings a table of his own | World, *Files* |

![Five dials, each with its meaning in words](images/screen-1-dials.png)

| Tab | What is entered | What is calculated beside it |
|---|---|---|
| Professions | People, pay of a beginner, skills | Time to move between professions, who lives with whom |
| People and families | Number of families, people alone, children, families close to the edge. How people differ: age, learning ability, tendency to spend | The shape of the crowd |
| Products | Necessity, normal amount, machines, margin, reaction to price; work and materials for one unit | The price, and what it is made of |
| Money and rules | Ownership, taxes, interest, each rule of help (who, how much, how long), what the government and the bank need | What each fifth owns; the tax rates after the correction of the start |

![Professions, and the answer to "is it stable" on the right](images/screen-1-world.png)

![People and families: the user describes the crowd, the program creates the people](images/screen-1-people.png)

![Money and rules: ownership, taxes, help, and what the government needs](images/screen-1-money.png)

**Every number opens the same box.** It can be one value, a guess (low, expected, high), a trend, or a table over time, and it carries its source. The form is the one of the [input model](input_model.md), section 2: only causes can have a trend, and a number inside a trend can itself be a guess.

![One box for every number: one value, a guess, a trend or a table](images/screen-number.png)

**Bringing a table** is the way to real data in stage 2. The user opens a CSV file or pastes from a spreadsheet, says what each column is, and sees a warning when a column does not mean what the model needs, for example average pay instead of the pay of a beginner.
The source stays with every number. The files stay on the user's computer.

![Text files with an error explained at its line, and matching the columns of a table](images/screen-1-files.png)

- Each number shows its unit, its allowed range, and whether it is *data*, a *guess* or a *choice*. What is refused is listed in the input model, section 8; the message stands beside the field, and in a file at its line.
- Undo and "back to the original" are always there. After any edit the answer to "is it stable?" becomes *not checked yet*, and the check runs before the change does.
- **What nobody can type is a result:** there is no field for how many people lose a job. Savings have no field either, because they follow from how people spend.
- **Not drawn yet:** the forms of parts that join later (trade with other countries, population groups, public services, the library). They use the same tables and the same box.

**The change** is a sentence for a simple change, and a table for a driver that reaches each industry in its own way. Before running, the user writes what he expects, so that a surprise can be recognised.

![A change as a sentence with blanks, with its curve](images/screen-2-change.png)

![AI as a driver: one row for each industry, with its size, its speed and its curve](images/screen-2-change-ai.png)

#### Entering data by a program

**Owner, 2027-01-02:** later the tool analyzes a real economy. Then nobody types product after product. Automatic deep research on every field, product and profession finds the numbers, and a tool puts them in. So there are always two ways in, by hand and by a program, to **the same description**.

*The steps below are Claude's proposal; what the owner decided is marked. The form of a record: [input model](input_model.md), section 11.*

| Step | What happens |
|---|---|
| 1. Ask | The tool writes a list of what the description still needs: each number with its meaning, unit and allowed range. It is a file that a research program can read |
| 2. Research | A program outside the simulator, for example one research agent for each product, looks for the numbers |
| 3. Deliver | It hands over JSON records through a command or a Python function (REQ-160) |
| 4. Check | The same checks as for a number typed by hand. The tool looks the number up in its source, and decides itself how strong it is (REQ-171). A number that is not found there is a *guess*. A record with an error is refused alone, with a reason that a program can read |
| 5. Make it fit | Numbers that were researched one by one do not add up: sales are not what was bought, jobs are not people. The weakest number gives way, inside its low and high (owner). If that is not enough, the tool names the contradiction and does not force it. The original stays beside the adjusted number |
| 6. Use | The description is built from the records, and a run remembers exactly which records it used |

- **All records are kept,** also when two sources disagree and when a newer one arrives. One is in use, and the others are visible. A number set by hand is in use until the user lets it go; a program never overwrites it.
- **Numbers enter by themselves** (owner). What passes the checks is used at once, and nobody has to approve it. Work by hand is an option: to enter or change a number, or to switch on "ask me first" for all numbers or for some.
- **Nothing waits, but nothing is hidden.** A number whose sources disagree, that jumped since the last time, or that changes the answer is used and marked, and the result says so *(proposed)*.
- **JSON files are the form of exchange.** A database can store the records when there are many. The engine knows neither: it receives a finished description.
- **The screen gets another job.** With hundreds of professions one does not type but supervises: what is missing, what is weak, where sources disagree, and above all which of these numbers moves the answer, so that research goes there first.

![Numbers from research: what is doubtful, what was adjusted, and what stops the run](images/screen-1-research.png)

*All numbers in this picture are invented.*

#### Level 2: how the information is shown

**The path of a result: finding, trend, cause, people, family.** Each screen answers one question and raises the next one.

**Trends, the main screen.** The title **is** the finding, in plain words (REQ-132). Below it stands the user's guess. Then come the two sheets, with what each kind of family can buy and the adults who have a job; one button shows pay and prices instead. This answers the owner's request
(question 6 of the interview): the trend of the economy is visible, and for each group separately.

![Trends: the finding, the guess, two sheets, the years, and both sheets in a table](images/screen-3-trends.png)

- **Beside each average stands how many are on the other side of it.** In year 3, families with both in A can buy as much as before on average on sheet 1, and yet 19 of 100 of them can buy clearly less. Without the second number the first one misleads.
- A group is made of the families as they were when the change began. Some leave A later, and the screen says so.
- Any measure of REQ-79 to 84 can take the place of a chart, and any chart can be split by profession, kind of family, age, wealth, or **by what the family owns**: a part of the saved work becomes profit, and the screen must be able to show who receives it. *Not drawn yet.*
- The verdict of REQ-86 is one line for each test: what people are short of, jobs, what the poorest can buy. *Only jobs are drawn so far.*
- If a sheet failed the history test at the speed of the change (REQ-131), the chart of jobs says so.

**Why did this happen?** The chain of causes, in the order in which it happened: one sentence and one small line for each link. The order comes from when each measure left its "no change" line. **An order in time does not prove a cause.** So each link can be
switched off, and the run repeated without it.

![Six links from less work in A to cheaper goods for all](images/screen-3-why.png)

![The same on sheet 2, in part: other events, and another order](images/screen-3-why-sheet-2.png)

**People.** One mark is one family, so one sees both levels of the model at once: each family, and what they add up to. The families stand in groups by the professions in the home, one sheet at a time (REQ-156). Beside it stands the simple guess (REQ-133).

![500 families as marks in three groups, year 3, and both sheets in a table](images/screen-4-people.png)

**One family.** Income against needs, month by month; below, what each adult was doing; below that, the events in words. An average has become a story. It is one family from one run, and the screen says so.

![One family over ten years: both lose their jobs, savings carry them, one moves to the other profession](images/screen-4-family.png)

![A family of sheet 2, in part](images/screen-4-family-sheet-2.png)

The two sheets have different families, because their ten quiet years were not the same. Each example was chosen because both adults lost their jobs early, and the screen says so.

**How sure.** Each guess is moved alone from its low to its high value, twice: starting from sheet 1 (light bar) and from sheet 2 (dark bar). The orange mark is the sheet itself, and the dashed line is *no change*. A long bar is a guess that matters. Some bars reach beyond both sheets, so the sheets are not limits. This tells the user **which fact to look for in the real world**. Beside it stands the history test (REQ-131).

![Which guess moves the number of jobs in years 5 to 10](images/screen-5-how-sure.png)

**Compare.** A row for each measure, a column for each option, both sheets one under the other. No option is marked as the best: the tool shows who gains and what it costs, and the user decides.

![Doing nothing, reskilling, the same half as good, and the same money to people or on goods](images/screen-6-compare.png)

**The difference from doing nothing is the large number,** so nobody has to subtract. Each difference is *clear*, *too small to matter* or *not known yet* (REQ-169). **The title may say only what holds also when the help works half as well** (REQ-116). The screen also shows **who gains less because of the help**, what the help is, and what it costs. **Jobs are averages over periods** (REQ-170).

**Building a help.** A help is a sentence with blanks, like a change (owner). One starts from a ready sentence and taps what should be different. The same help can be written by a program.

![A help as a sentence with blanks, and the same as JSON](images/screen-6-policy.png)

| Ready sentence | In the model |
|---|---|
| Learn a new profession | REQ-116; tried |
| A higher or longer benefit | REQ-116, a next policy; only the higher one was tried |
| More for the poorest; a lower tax; work for the government | REQ-116, next policies; **not tried** |

- Each help stands beside doing nothing, beside itself half as good, beside the same money given to people or spent on goods, and beside the same help paid by taxes at once (REQ-115, 117).
- The screen says whether a help was ever tried. What it costs in total and whom it helps are results and have no blank.

**One click away from Trends, not drawn yet:** moves between professions (who left, where they arrived, who got stuck), and a map of where the money goes between families, firms, bank and government in a chosen month. They answer "why", so they belong to that screen.

**Two more rules:**

- **A run starts when the user asks,** not at every movement of a slider. Progress is shown, and a run can be stopped. The first repeat is shown at once, marked "one run".
- **The computer comes first** (owner). A phone is an option for later, and then for reading and not for building.

#### Three ways to use the same engine

| Way | Good for |
|---|---|
| Screen | Playing, exploring, showing to others |
| Terminal command | Repeating exactly, and running many |
| Notebook | Digging into one run with one's own analysis; optional |

**A risk in the chosen technology.** Streamlit runs its program again after each movement of a control. A slider that moves four charts and 500 marks together, or plays by itself, may be slow there *(not tried)*. The proposal: keep Streamlit for World, Change and Compare, and draw the
results in one small page inside it that receives all months at once. This is open question Q28, and is tried before the screen is built.

| ID | Requirement |
|---|---|
| REQ-100 | The screen contains no economic logic. Everything it does can also be done from the terminal, with the same result |
| REQ-101 | A change can be defined, run and compared with the run without it, entirely from the screen |
| REQ-102 | What was set on the screen can be saved as the same text files the terminal uses, and opened again |
| REQ-103 | A single household can be followed month by month: income, needs, spending, savings, debts, and what each adult was doing |
| REQ-104 | A run that fails the balance check, or an economy that is not stable, is shown clearly and its results are not presented as valid |
| REQ-105 | Two or more runs can be compared side by side, for example equal and concentrated ownership, or doing nothing and a policy |
| REQ-106 | A new user can pick a ready economy, add a change and see the result without typing a number that is not part of the change |
| REQ-107 | Each ready economy has passed the balance and stability checks |
| REQ-108 | A change is shown as a sentence or a table, and as a curve, before it is run |
| REQ-109 | The crowd view shows every household in any month, and a click opens its story |
| REQ-135 | One window with a home and six steps. New parts of the model do not add steps |
| REQ-136 | One time slider for all result screens, which keeps its position between them and can play by itself |
| REQ-137 | The result screens show both sets of choices, as two sheets. Two screens follow one story, *Why* and *One family*: they name their sheet, and one button shows the same question on the other. No set can be seen, saved or shared as if it were the only one. Where they disagree, the screen says so |
| REQ-138 | The title of Trends is the finding and the guess on which it turns. It is put together from fixed sentences and the tests, not written freely, so the same results always give the same title |
| REQ-139 | Each link in the chain of causes names the measure, the month in which it left the "no change" line, and the run without that link, if it was made. Until then it says "came after", not "because of" |
| REQ-140 | Numbers on different screens that have the same name come from the same runs. If they come from another experiment or another number of runs, the screen says so |
| REQ-141 | Before the answer the user is asked for a guess, by choosing from fixed answers. He may skip it. The guess is saved with the experiment and shown beside the finding |
| REQ-154 | Beside each average of a group stands the number of its families that are clearly on the other side: by more than 5%, each family compared with itself in the run with no change |
| REQ-156 | Families or groups that stand side by side in one picture come from the same sheet and the same year |
| REQ-157 | Each result screen leads to the next question with a button |
| REQ-158 | A difference is written in words ("4.2 fewer", "lower") with its unit, not only with a sign, because fewer is bad for jobs and good for families in need |
| REQ-159 | Everything that can be entered on a screen can also be entered by a program, and the other way round (owner). Both pass the same checks and change the same description |
| REQ-160 | Each number that a program delivers is a record: an identity of its own; the item, by a fixed name and a code of a public classification (occupations ISCO, industries NACE); what exactly was measured, in the words of the source; value, low and high, with low ≤ value ≤ high; unit, and for money the currency and the year of its prices; place; the period, from and to; publisher, address, table or page, and the quoted words; finder and date |
| REQ-161 | A program never overwrites a number that was set by hand, and **only a person can set one by hand**. All records are kept, a record can be withdrawn but not deleted, and each run saves the chosen records, the adjusted values and the version of the tool, so that it can be repeated |
| REQ-162 | The tool can list what is missing or weak, in a form a program can read, ordered by how much it moves the answer |
| REQ-163 | A delivered number that passes the checks is used without approval. Approval by a person is an option that is off at the start (owner) |
| REQ-164 | Numbers that entered by themselves and are doubtful are marked, and a result that depends on them says so |
| REQ-165 | When numbers contradict each other, the weakest moves, and only between its low and high. A number set by hand and an official total never move. What cannot be made to fit is named and not forced (owner) |
| REQ-166 | A policy is written as a sentence with blanks, from ready sentences; a program can write the same. Only policies that the model can calculate are offered, and one that was never tried says so (owner: the sentence) |
| REQ-169 | **Three words for a difference.** Before the run the smallest difference that matters is fixed; by default 0.3 of 100 adults with a job, 1 of 100 families, 1% of what families can buy, and 500 of debt (`ASSUMPTION`). With its 95% range from paired runs: *clear* = the range does not include zero and the difference is at least that large; *too small to matter* = the whole range is smaller; otherwise *not known yet*. The screen says that this covers luck only, and not the guesses. One main measure is named before the run: jobs in years 5 to 10. No title rests on a difference that is not clear |
| REQ-170 | A statement about jobs, pay or prices after the first years rests on the **average over a period**, not on one year: years 0 to 5, 5 to 10 and 10 to 20 after the change. The sum over years 0 to 20 stands beside them, because on sheet 2 pay and people swing in about 16 years and a shorter window catches a part of the swing. If a difference still grows at the end, the result says *still moving*. Single years are shown in the charts |
| REQ-171 | **The tool decides how strong a number is, never the sender.** It opens the address and looks for the value and the quoted words. Found at a statistics office: *statistics* or *official total*; found elsewhere: *study*; not found: *guess*, and it is marked. Two records from the same publisher count as one |
| REQ-172 | A definition that differs from the one the model needs (average pay instead of the pay of a beginner) is refused, unless the record says how it was converted and from which source |
| REQ-173 | Records are chosen in a fixed order: by hand; then the period nearest to the base year of the economy; then strength; then the latest publication; then the identity. Older than 5 years (`ASSUMPTION`) counts one step weaker |
| REQ-174 | Each field is *measured*, *derived* (with its method), or a *choice of the model* that no source can have, for example necessity. Nobody researches the last kind. A missing measured number takes a default from a list, with a wide low and high, and the result says so |
| REQ-175 | **"Not a forecast" never disappears.** When real data is loaded, "invented" is replaced by what part of the inputs is sourced, guessed and chosen |
| REQ-176 | With many numbers they are varied in named groups and not one by one; the parts of a group that move the answer are then opened. After each variation the numbers are made to fit again |
| REQ-177 | One simulated person can stand for many real people. The number is shown, money and totals are divided by it, and a profession with fewer than 30 simulated people (`ASSUMPTION`) is joined with its nearest one or refused |
| REQ-155 | Until real data is loaded, ready economies use neutral names for professions and products. An example with real names carries "invented" in its title |
| REQ-142 | A group keeps its color and its kind of line on all screens, in all saved pictures |
| REQ-143 | Dials, tables and files edit the same description. A dial shows in words what its value means, and "set by hand" when a table no longer agrees with it |
| REQ-144 | Any number is entered in one box with four forms: one value, a guess, a trend, a table over time. It keeps its source |
| REQ-145 | A table (CSV, or pasted) is brought in by saying what each column is. Nothing is taken over before the user has seen the rows and the warnings |
| REQ-146 | After an edit, the earlier answer about stability is no longer shown as valid. The check runs before the change |

### 1.13a Look and feel

**Status: the style is decided by the owner on 2027-01-02: style 15, *two sheets*.** The details below were corrected after six outside reviewers. The owner confirmed that the sheet rolls upward. Chapter 1.13 says how the tool is organized and how it behaves. This one says what it looks like and what it feels like to hold.
How it was chosen, and the 22 styles that were drawn: [reviews](reviews.md#the-screens-and-the-look-five-designers).

#### The idea

**The same change is calculated under two sets of rules (REQ-130). Each set is a sheet of paper, with the same charts in the same places. One sheet lies on the other, and the user rolls the upper one up with his hand. Where the lines under it go elsewhere, nobody knows the answer.**

![Trends: the light sheet lies on the dark one, whose edge is visible below](images/screen-3-trends.png)

Why this fits the tool: its most important message is also the hardest one, "this we do not know, and here is why". In this style it is not small print but the thing one does with the hand.

| It is | It is not |
|---|---|
| Warm and curious, like a good museum for grown-ups | Cute, or a game about people who lose their jobs |
| Serious about numbers | Official, like a bank or a ministry |
| Calm: one thing moves at a time | A control room full of blinking lights |
| Honest about what is not known | Mysterious |

#### The language

![Lines, marks, tags and words that mean one thing everywhere](images/screen-language.png)

| Thing | Always looks like |
|---|---|
| **Sheet 1,** spending lags | Light paper, dark ink. It lies on top |
| **Sheet 2,** spending keeps up | Dark paper, light ink. It lies below |
| **Between them,** undetermined | Stripes |
| **What can be changed** | Yellow: a number, the year, the edge of the sheet. Nothing else is yellow, and a result never is |
| A group | One color **and** one kind of line: A orange and solid, B blue and dashed, families with both green and dotted. On the dark sheet the same colors, lighter. Many groups: up to four have a color, the others are gray. The tool first picks those that fell most, and the user changes it with one tap |
| The whole economy, and products | The ink of the sheet, solid |
| No change | Thin and dashed |
| The range over many runs | A shade around the line: 8 of 10 runs fall inside |
| The state of a family | The shape: a dot, a half-filled circle, a square. The worst state wins |
| Where a number comes from | A tag: *data*, *guess*, *choice* |

- **One name for one thing.** What the model calls the two sets of choices is called *sheet 1* and *sheet 2* on every screen, and nothing else.
- **Words that mean one thing.** *Holds:* the same on both sheets, and in at least 80% of the settings. *Undetermined:* it depends on a choice, and the screen says on which. *Gains least* is for an average; *loses* and *is hurt* only for families that were counted.
- **What we do not do:** two scales in one chart; green for good and red for bad, because what is good for one family is bad for another; a number without "no change" beside it; more than four charts before somebody asks; pictures of weather, because weather means a forecast.
- **Nothing is told by color alone.** Everything works with the keyboard, and each chart has a table behind it that can be saved.
- **Economic terms are explained** where they appear, in one sentence.

#### The sheet

- **It rolls upward, not sideways.** The years run from left to right, so an edge that moves sideways always stands on a year, and everybody reads the dark side as "later". All six outside reviewers did. An edge that moves up never touches the years.
- **At rest sheet 1 covers everything except a dark strip at the bottom,** which says: "The same 20 years under other rules. Pull the edge up." The user makes the first roll himself.
- It is moved by its yellow handle, which stands in the margin and covers no number, or with two buttons, *Sheet 1* and *Sheet 2*, which also work with the keyboard. Dragging anywhere else on the chart moves **the year**.
- **Both sheets are on the picture of jobs in every year, wherever the roll stands:** the line of the other sheet is thin, and the area between the two is striped. The table below shows both in full. So the roll uncovers a world; it is not needed to find a number.
- **One picture never shows groups from two sheets side by side** as if they could be compared. On *People* the whole of one sheet is shown first, and the table below counts both, beside "no change".
- On *Compare* the sheets lie one under the other, because there the eye must go along the rows. On *How sure* both are marked on the scale. *Why* and *One family* lie on sheet 1, with the edge of sheet 2 under them.
- More than two sets: one chooses which two lie on each other.

**The page that one saves** (REQ-147) shows both sheets whole, one under the other, and "invented economy, not a forecast" stands inside each picture, so that it stays when somebody cuts a piece out.

![The page to save: the finding, both sheets whole, and the table](images/screen-saved-page.png)

#### Details

| | Value | Note |
|---|---|---|
| Light sheet, dark sheet | `#FBF5E9`, `#3B1644` | Contrast of the ink: 15.8 and 15.2. **The dark purple is used for sheet 2 and for nothing else** |
| The table on which the sheets lie, and the list of steps | `#F1E7D3`, `#E2D2B4` | Darker than the sheet, so that one sees paper. Buttons are ink |
| Ink, quiet text | `#2A1230`, `#5A4655`; on dark `#FFFFFF`, `#EBDCF0` | |
| Groups on light | `#B34700`, `#00806A`, `#1F55B5`, and a fourth `#D6409F` | Contrast 3.8 or more; names are always written in ink. Checked by calculation: also color-blind readers can tell all four apart |
| Groups on dark | `#E87A35`, `#2BB08F`, `#5F8BFF`, `#C957C9` | Contrast 4.1 or more. Same check |
| Can be changed | `#FFD447`, in fields `#FFE58A` | Contrast of the ink 12 or more |
| Letters | Titles Bitter, everything else Source Sans 3 | Free |
| Sizes | Finding 31, titles 19, text 16, small labels 13 or more **as seen on the screen** | Letters inside a picture shrink with it. The drawings still break this on narrow windows |
| Movement | The sheet follows the finger. Nothing moves when nobody touched it, except *Play* | |

**With ten professions**

Drawn with **invented numbers**, because the test program knows only two professions. The style holds, with these rules:

| Screen | What changes with many groups |
|---|---|
| Trends | Lines of at most four groups have a color and their name at the end; the rest are thin and gray. The table below holds all of them, the worst first, and a tap on a name gives or takes a color |
| People | The marks have one color, and the name stands above each group. The sheet never stops halfway: groups in the upper rows would be compared with groups of the other sheet below (REQ-156). A picture of dots compares all groups on both sheets |
| World | A table with a search. Who can become what is a table of months, darker for longer. With hundreds one chooses a profession and sees the ten nearest |
| Everywhere | A family has one place: with the profession that earned most when the change began. So nobody is counted twice, and the place does not depend on the result |

![Trends with ten professions, invented numbers](images/screen-ten-trends.png)

![People with ten professions, invented numbers](images/screen-ten-people.png)

![Months of training between ten professions, invented numbers](images/screen-ten-world.png)

**Known weak points**

| What | What is done |
|---|---|
| In gray, orange and blue are nearly the same (contrast 1.3 and 1.0) | The kind of line carries the difference. Where there is no line, as in the crowd, the name of the group stands above it |
| Dark and light are taken by the two sheets, so there is no "dark mode" | Accepted |

| ID | Requirement |
|---|---|
| REQ-147 | A finding is saved or shared only as one page together with the change, both sheets, on what it turns, and the words "invented economy, not a forecast" while that is so |
| REQ-148 | Every state of the table in 1.13 (first visit, nothing run, running, edited, not stable, sheets disagree, wrong file, failed check) has its own screen |
| REQ-149 | Before the screen is called finished, five people who have not seen it do the tasks of 1.13, and the result is written down, also when it fails. One of them has lost a job, if possible |
| REQ-150 | The style is separate from what is shown: colors, letters and the drawing of marks are in one place, and changing them changes no number, word or order |
| REQ-151 | "No change", "undetermined" and the exact numbers are on the screen wherever the roll stands |
| REQ-152 | The screen is built for a computer, in English (owner). It works with the keyboard, in gray, and with "less motion". A phone is an option for later |
| REQ-167 | With more groups than colors, at most four are colored, all are in the table, and the user chooses which |
| REQ-168 | With more than three groups a family belongs to the profession in the home that earned most when the change began |
| REQ-153 | Yellow means "you can change this", on all screens, and is used for nothing else |

### 1.14 Settings

Every value and range is an `ASSUMPTION`, chosen by Claude as a first guess and not taken from data. The owner has not reviewed them, except where the note says so. Values that describe one economy (recipes, normal amounts, tax rates, movement
table) are in its own file and are not listed here.

| Setting | Unit | First value | Range | Note |
|---|---|---|---|---|
| `<HABIT>` | months | 48 | 12-120 | How slowly the usual level follows |
| `<HOLD>` | share | 0 | 0-1 | Part of the usual level that never adapts. 0: unemployment can settle at a new level (owner's decision); above 0 it returns in the end. Both are always run |
| `<START UNEMPLOYMENT>` | share | 0.05 | 0.03-0.08 | Decided by the owner as the normal start; each economy can set another value |
| `<MATCH CHANCE>` | chance | 0.7 | 0.5-0.9 | Together with the quit rate it must allow the starting unemployment; otherwise the start is refused |
| `<WAGE SPEED>` | per month | 0.03 | 0.01-0.05 | Near the start it means the same as before the correction of REQ-35. At 0.1 a reviewer found endless waves of pay and retraining |
| `<SMOOTHING>` | share per month | 0.2 | 0.1-0.4 | Of the tightness that wages follow |
| `<WAGE LIMIT>` | share per month | 0.005 | 0.002-0.01 |  |
| `<WAGE FLOOR>` | share of the average going wage | 0.4 | 0.2-0.6 |  |
| `<QUIT RATE>` | share per month | 0.015 | 0.01-0.02 | In calm times |
| `<QUIT FLOOR>` | share | 0.5 | 0.3-0.8 | Part of normal movement that does not stop in bad times |
| `<ADVERT CAP>` | number | 3 | 2-5 |  |
| `<MAX SHARE>` | share of jobs per month | 0.05 | 0.02-0.2 | Fastest dismissal |
| `<PATIENCE>` | months | 6 | 3-12 |  |
| `<CHOICE SHARPNESS>` | number | 8 | 4-12 | How strongly new adults follow the better prospect |
| `<GIVE UP>` | months | 24 | 12-60 |  |
| `<MONTHS PER SKILL>` | months | 24 | 6-60 | For a whole missing skill at adaptability 1. Used when a skill has no years of its own (REQ-125) |
| `<FAIL RATE>` | share | 0.3 | 0-0.6 |  |
| `<TRAINING COST>` | months of an average wage | 6 | 0-24 | For a whole missing skill |
| `<AGE LOSS>` | share | 0.3 | 0-0.6 | How much adaptability falls over a working life |
| `<COMPETITION>` | share | 0.5 and 1 | 0-1 | Part of the saving of a new recipe that reaches the price at once. Both values are always run (REQ-130) |
| `<ROOM>` | share of cost | 0.13 | 0-0.25 | How far the margin may rise above its first value before others press it down. Below 1 in `<COMPETITION>`, owners can keep this much for good |
| `<LOWEST MARGIN>` | share of cost | 0.02 | 0-0.05 |  |
| `<SHORTAGE STEP>` | points of margin per month | 0.005 | 0.001-0.02 |  |
| `<SURPLUS STEP>` | points of margin per month | 0.005 | 0.001-0.02 |  |
| `<FADE>` | months | 12 | 6-36 | How fast the price of a shortage disappears. Together with `<SHORTAGE STEP>` it is also its limit |
| `<PRESS>` | share of the excess per month | 0.02 | 0.005-0.05 | How fast others press a high margin down |
| `<PAYBACK MONTHS>` | months | 24 | 6-60 | When the firm itself decides on a new recipe |
| `<DEMAND SPEED>` | per month | 0.3 | 0.05-0.6 |  |
| `<STOCK CORRECTION>` | share per month | 0.3 | 0.1-0.6 |  |
| `<WANTED STOCK>` | months of demand | 0.5 | 0.2-1 |  |
| `<GROWTH LIMIT>` | share of machines per month | 0.02 | 0.005-0.03 | Only for missing machines |
| `<MACHINE WEAR>` | share per month | 0.005 | 0.003-0.01 |  |
| `<HOME WEAR>` | share per month | 0.0015 | 0.0005-0.003 |  |
| `<SPARE>` | share of machines | 0.1 | 0.05-0.2 | Kept above what demand needs |
| `<BUILD SPEED>` | share of the gap per month | 0.02 | 0.005-0.03 | **Sensitive.** At 0.01 firms cannot follow an economy that grows by 2% a year; at 0.04 and above small pushes became long swings. Always examined (REQ-93) |
| `<REPAIR SPEED>` | share of what is missing per month | 0.04 | 0.02-0.06 | **Sensitive** in the same way |
| `<PAYOUT>` | share of profit | 0.7 | 0.3-1 |  |
| `<CASH BUFFER>` | months of costs | 1 | 0.5-3 |  |
| `<TENDENCY>` | share, average | 0.5 | 0.2-0.8 | Spread is set beside it |
| `<USE OF SAVINGS>` | share per month | 0.025 | 0.0125-0.09 | Widened to include a published value reported by a reviewer |
| `<CAUTION>` | number, average | 0 (off) | 0-5 |  |
| `<WORRY HORIZON>` | months | 6 | 3-24 |  |
| `<LOAN TERM>` | months | 120 | 12-360 |  |
| `<MISSED LIMIT>` | months | 6 | 3-12 |  |
| `<DEBT SERVICE LIMIT>` | share of income | 0.35 | 0.2-0.5 |  |
| `<BANK MINIMUM>` | share of loans | 0.08 | 0.04-0.15 |  |
| `<LOAN SHARE>` | share of the value of machines | 0.1 | 0.03-0.15 | The normal loan of a firm |
| `<BANK TARGET>` | share of loans, **above** the minimum | 0.04 | 0.01-0.1 |  |
| `<DEBT STRENGTH>` | number | 0.9 | 0.2-2 | 0.9: debt 10% above its goal raises each tax rate by 9% of itself |
| `<TAX SPEED>` | share per month | 0.1 | 0.03-0.3 |  |
| `<PRICE PULL>` | share per month | 0 (off) | 0-0.01 | A policy of the government, not part of the normal run |
| `<UNEMPLOYMENT BENEFIT>` | share of the last wage | 0.5 | 0.2-0.8 | For 12 months |
| `<CHILD ALLOWANCE>` | share of the child's needs at starting prices | 0.5 | 0-1 | Until `<ADULT AGE>` |
| `<INCOME SUPPORT LINE>` | share of the household's needs | 0.7 | 0-1.1 | At 1 nobody can be in hardship, and the model cannot show who is hurt. What is there before the change is not counted |
| `<BASE RATE>` | per year | 0.02 | 0-0.05 |  |
| `<LOAN SPREAD>` | per year | 0.02 | 0.01-0.05 |  |
| `<DEPOSIT SPREAD>` | per year | 0.01 | 0-0.03 |  |
| `<RATE STRENGTH>` | number | 1.5 | 1-3 | Only with the central bank's rule on |
| `<RICHER SAVE MORE>` | number | 0 | 0-0.5 |  |
| `<EDUCATION BONUS>` | per year | 0.03 | 0-0.1 |  |
| `<ADULT AGE>` | years | 22 | 18-26 |  |
| `<WORKING LIFE>` | years | 40 | 35-50 |  |
| `<YEARS AFTER WORK>` | years | 20 | 10-30 | Average |
| `<PENSION PART>` | share of wage | 0.12 | 0-0.2 |  |
| `<FUND CASH>` | months of pensions | 6 | 3-24 |  |
| `<YEARS OF PROFIT>` | years | 12 | 5-25 |  |
| `<SPARE MONEY>` | months of needs | 12 | 6-36 |  |
| `<NEW MONEY>` | share | 0.5 | 0-1 | How much of the spending on a new product comes on top of other spending. Decides the result, so it is always shown from 0 to 1. Not in the core |
| `<RATE SPEED>` | per month | 0.03 | 0.01-0.1 | How fast the exchange rate answers a gap in trade. **Decides the sign of jobs in year 10**, so 0.01, 0.03 and 0.1 are always shown. Not in the core |
| `<DIFFERENCES>` | share | 0.5 | 0.3-0.9 | How much the gain from a driver differs inside an industry. Not in the core |
| `<SWITCHING>` | number | 0 | 0-0.5 | How strongly firms answer to pay compared with the price of machines (REQ-49). Not in the core |
| `<HOME STEP>` | share per month | 0.01 | 0.002-0.03 |  |
| `<FIRST PART>` | share of the price | 0.25 | 0.1-0.5 |  |
| `<RETURN LIMIT>` | months | 120 | 60-240 |  |
| `<SERVICE MONTHS>` | months | 0 (off) | 0-36 |  |

**Numbers written inside the rules.** They are `ASSUMPTION` too, and are listed here so that none is hidden. In the code each gets a name, like the settings above.

| Number | Where | What it does |
|---|---|---|
| 5% | REQ-25 | How much of the needs may be missing before it counts as hardship. Always shown also at 2% and 10% |
| 12 months | REQ-53 | How long the unemployment benefit is paid |
| 1/5 a month | REQ-31 | How fast a firm learns what share of its advertised jobs is filled |
| 1/10 a month | REQ-44, 110 | How much of the spare cash or capital is paid out |
| 2% | REQ-44 | Missing machines that stop the payout of profit |
| 5% | REQ-47 | How far stock may be from normal before the price reacts |
| 1/24 a month | REQ-50, 66 | How fast the normal loan of a firm, and rent, move to their level |
| 45 years | REQ-10, 17 | The oldest age at which a family gets a child |
| 1.5 | REQ-37 | Limit on how much more people leave their jobs in very good times |
| 36 months, 60 months, 1/12 a month, 1.1 and 1.5 times, one half | [New product](extensions.md) | How a new product and its firm grow, and how much investors pay |

## 2. Open questions

> Ten reviewers answered these questions on 2027-01-02 ([reviews](reviews.md)), and the owner adopted their recommendations.

**Waiting for the owner**

| # | Question | What Claude suggests |
|---|---|---|
| Q35 | Is the screen Trends built right after epic 2, or with all the others in epic 6? | After epic 2: a picture also shows errors that tables hide. Until this is decided it stays in epic 6 |

On 2027-01-02 he asked Claude to conclude what it could. What was concluded that way is in the log, marked *Claude, by the owner's mandate*, and he can change it.

**Work that is not done yet**

| # | What | Where |
|---|---|---|
| Q14 | Try the rule for firms that answer to pay | REQ-49 |
| Q16 | A training firm that receives the money of reskilling. Until then it buys product Y | REQ-116, M18 |
| Q17 | Investors in a new firm pay in step 4 (decided); the test paid after shopping and is to be repeated | [New products](extensions.md), section 1 |
| Q18 | Sources for the facts of REQ-78 and REQ-131 | |
| Q24 | The start of an economy whose population already grows | REQ-128 |
| Q25 | Try the rest of the input model: groups, public services, new skills, wants that move, several drivers | [Input model](input_model.md), section 9 |
| Q28 | Is the time slider quick enough in Streamlit, or do the result screens need one small page inside it? To be tried before the screen is built | 1.13 |

Smaller points marked *proposed* or *provisional* are in the data model, section 10.

**Answered**

| # | Question | Answer |
|---|---|---|
| Q31 | May an example use real names before there is real data? | Only with "invented" in its title; ready economies use neutral names (REQ-155) |
| Q12 | The ranges of the settings that decide | The ranges of 1.14 are used from the start. They are a starting point and not evidence: a conclusion that rests on them says so |
| Q34 | How are researched numbers made to fit together? | The smallest total move, where a weak number moves more easily than a strong one, inside every low and high, and with the fixed numbers fixed (weighted least squares with limits). Tried on invented tables: [input model](input_model.md), section 11 |
| Q1 | Build our own Python model, or extend BeforeIT (Julia, Bank of Italy)? | Our own, in Python |
| Q2 | Is the basic unit a person or a household? | Both |
| Q3 | Time step: a month or a year? | A month |
| Q4 | Which parts of the economy are in the first version? | All are defined; the core and the order of the rest are in 1.10a |
| Q5 | Who will use it? | Anyone; see section 0 |
| Q15 | The second bad time of poor families after half of the machines is destroyed | Mostly because nobody is replaced in the core; nearly gone when people are |
| Q26 | Why *spending keeps up* failed the history test at 2% a year | Firms bought machines too slowly for a growing economy. `<BUILD SPEED>` is now 0.02 |
| Q27 | Poor families disappeared when people are replaced | They are now drawn at random and have five dependants (REQ-129) |
| Q20 | Is the model, with the input model, good enough to go on? | Yes (owner). It is updated as we progress; parts never tried stay marked so |
| Q7 | How long is a run? | The user chooses; 20 years after the change by default, read after 3, 10 and 20 |
| Q8 | Are the questions in the data model, section 8, right? | Yes, with one more: which guess turns the answer |
| Q9, Q10 | The corrections of the core; new products and policies | Adopted, with the fixes of the big review |
| Q11 | Hardship at 5% of the needs | Yes; also shown at 2% and 10% |
| Q13 | Technology | Yes. The speed is measured in the first sprint |
| Q19 | The start without luck | Dropped |
| Q21 | People grow older | Yes, first after the core, in a simple form (REQ-129) |
| Q22 | A simple exchange rate | Yes, always with three speeds |
| Q23 | The order of the parts | 1.10a |

## 3. Decisions log

Newest day first. A decision that was changed later says so.

| Date | Decision | Why |
|---|---|---|
| 2027-01-02 | **Epic 1 starts; its requirements (REQ-178 to 192) are approved as written.** Each finished sprint is pushed to `main` | Owner |
| 2027-01-02 | **Development, Python and long runs happen on the owner's Windows PC.** This replaces the Linux VM | Owner |
| 2027-01-02 | **The work is done on the owner's own computer,** in a Linux VM, steered from his phone. The cloud is plan B **Changed later: on the Windows PC itself.** | Owner |
| 2027-01-02 | **Claude runs a whole epic without stopping, and meets the owner at its end.** Reviewers before and after each sprint | Owner |
| 2027-01-02 | **Twelve epics instead of ten.** Testing the guesses comes before help and includes the repair of the history test; AI is split from trade; new products come before trade; loans, caution and pensions come before real data | Owner adopted, after three reviewers |
| 2027-01-02 | The road is a list of epics, in section 0a, and replaces the nine steps of 1.10a. First with ten titles | Owner |
| 2027-01-02 | Six outside reviewers judged the screens, experience and graphics alike. The sheet rolls upward, People shows one sheet at a time, the dark purple means only sheet 2, both sheets are marked on How sure, and there is a page to save (REQ-156 to 158) | Claude |
| 2027-01-02 | Compare shows who gains less, the help half as good, and the same money on goods. *Withdrawn:* that reskilling helps for ten years on both sheets, and that it lowers the debt | Claude, after the third review, with 96 new runs |
| 2027-01-02 | **The verdict of REQ-86 is read over years 5 to 10 and 10 to 20, and can be *undetermined*.** Before, a disagreement on jobs could be hidden behind "ends well". *This changes what the owner agreed on 2027-01-01* | Claude, after the third review; the owner can turn it back |
| 2027-01-02 | The history test fails in both directions; both sheets fail at 1%. The two sheets are two cases, not limits | Claude, after the third review |
| 2027-01-02 | The content of the first version is one list (1.10a) | Claude, after the third review |
| 2027-01-02 | The tool judges the strength of a researched number, and "not a forecast" never disappears (REQ-160, 161, 171 to 177). Automatic entry stays | Claude, after the third review |
| 2027-01-02 | The screen chapter is closed for now. Q12, Q31 and Q34 are answered, and the proposals of REQ-155, 160 to 162, 164 and 168 are adopted | Claude, by the owner's mandate ("conclude as much as you feel comfortable") |
| 2027-01-02 | Results after the first years are read as averages over a period (REQ-170), because on sheet 2 jobs and pay swing between the professions and one year can mislead | Claude, by the owner's mandate |
| 2027-01-02 | Both sheets on Why and One family. Compare has 24 runs, marks what could be chance, and explains why reskilling lowers the debt on sheet 1 in year 10. Not reviewed | Claude |
| 2027-01-02 | **English only. The computer comes first; a phone is an option** | Owner |
| 2027-01-02 | The style was tested with ten professions, in invented numbers, and holds with REQ-167 and 168. New group colors that pass a check for color-blind readers | Claude, for the owner's review |
| 2027-01-02 | **A help is a sentence with blanks, with ready sentences to start from** | Owner agreed with Claude's suggestion |
| 2027-01-02 | **The weakest number gives way; numbers set by hand are never moved** | Owner |
| 2027-01-02 | **Researched numbers enter by themselves; by hand is an option** | Owner |
| 2027-01-02 | **Two ways in, by hand and by a program,** because later automatic research fills the numbers of a real economy (REQ-159). The form of it is a proposal | Owner; the form: Claude |
| 2027-01-02 | **The sheet rolls upward** | Owner |
| 2027-01-02 | **The style of the tool is number 15, two sheets** | Owner |
| 2027-01-02 | The designers' points went into 1.13: who loses beside each average, both sets always together, How sure before Compare, a guess by choosing, questions of ordinary people on Home, one name for the two sets. Claude announced this before the choice; the owner sees it on the screens | Claude, for the owner's review |
| 2027-01-02 | Five designers reviewed the screens and the 12 styles and added ten. Their points are recorded, clear faults are corrected, and the rest waits for the owner (Q29, Q30) | Owner asked for the review |
| 2027-01-02 | *Proposed, not decided:* the chapter about the user experience is completed (for whom, the path, the first ten minutes, all states, how it is tested), and look and feel has its own chapter, 1.13a, with the 12 styles and a proposed mix | Owner asked for both chapters, and for five designers to criticize them and add two designs each |
| 2027-01-02 | The style of the screens is open again: the owner wants a look that stands out. 12 styles are drawn for one screen, and he chooses before the external review | Owner |
| 2027-01-02 | *Proposed, not decided:* the screens for entering data: dials, four tables, one box for every number, files and bringing a table | Owner asked how data is entered, and the drawings showed only one table; he agreed that the rest is drawn before the external review |
| 2027-01-02 | *Proposed, not decided:* the screen chapter is written again in two levels: one window with six steps, and one visual language. All screens drawn with output of the throwaway program | Owner asked for two levels, everything defined, for his review and then an external one |
| 2027-01-02 | **The definition of the model is complete enough to continue,** and is updated as we progress. Next: the chapter about the screen | Owner |
| 2027-01-02 | Firms close 2% of the gap in their machines each month, not 1%; poor families are defined so that they stay | Owner agreed that Claude works on these two problems; the form is Claude's |
| 2027-01-02 | **The recommendations of the big review are adopted:** every result about jobs under two sets of choices; people are replaced before any conclusion; the headline is the guess that decides; 20 years by default; the corrections of pay, margin, adoption and trade; a smaller first version | Owner: "Adopt the recommendations and fix it". The exact form is Claude's |
| 2027-01-02 | The library stays in the plan, although one reviewer would remove it | The owner asked for it |
| 2027-01-02 | What the user enters is a model of its own: economy, library, scenario and run. With drivers and adoption, skills that differ in difficulty, population groups, public services that follow the population, imaginary new work, guesses with a range, and no limit on the number of elements | Owner, in conversation; the exact form is Claude's proposal |
| 2027-01-02 | The supplier of AI can be abroad; then it is only a cost, an ordinary import | Owner |
| 2027-01-02 | A small outside world: imports and exports that react to price | Owner agreed with Claude's suggestion, after he asked whether AI is not simply an import. **The exchange rate was added by Claude afterwards:** without it money left without end in the test |
| 2027-01-02 | Families differ in their number of children, by statistics the user gives; the population stays steady; nobody dies before retirement, except through a change | Owner agreed with Claude's suggestion. The earlier rule, as many births as deaths, was tried in a small program with 400 children at the start: working people became 7% fewer in 10 years and 14% in 20. The new rule kept their number exactly, for 40 years |
| 2027-01-02 | The user must see the trend of the economy over time, for each group. How to show it is decided later, in the screen chapter | Owner |
| 2027-01-02 | The whole spec was made consistent with itself: outdated answers, questions and pictures marked, and hidden numbers listed (1.14) | Owner's request, before his own review |
| 2027-01-02 | Two rules of the approved core corrected: the price of a shortage always fades and is limited (REQ-47), and when a firm that misses machines pays its owners (REQ-44). The earthquakes became milder | Claude, after the review of the additions. Adopted by the owner with the big review |
| 2027-01-02 | New order after the core: policies, new products, firms that use more people when pay falls, and then passing of time and the rest | Owner agreed with Claude's suggestion |
| 2027-01-02 | The user can assume new products that need updated skills (REQ-114) | Owner |
| 2027-01-02 | The tool helps to decide on a policy, for example investing in reskilling compared with doing nothing (REQ-115, 116) | Owner. It fits the earlier decision: the government does nothing by itself, and help is a separate experiment |
| 2027-01-02 | Anyone can use it. The main goal: answer "will AI do ...?", and show by simulation how the economy adapts | Owner |
| 2027-01-02 | **The model definition of the core is approved** | Owner, after the final check by three reviewers. It does not start the backlog or any code |
| 2027-01-02 | In the core the bank does not lend to households | Owner agreed with Claude's suggestion |
| 2027-01-02 | One household in ten starts close to the edge | Owner agreed with Claude's suggestion |
| 2027-01-02 | In hardship = misses more than 5% of its needs | Claude's proposal; adopted by the owner with the big review |
| 2027-01-01 | In the core a product needs a fixed amount of work, also when pay falls. Later an option, to compare (REQ-49, M38) | Owner agreed with Claude's suggestion |
| 2027-01-01 | Pay falls as easily as it rises: one limit for both directions | Owner's decision, against Claude's suggestion of slower falls |
| 2027-01-01 | Fourth revision of the rules: slower wages, a floor for normal movement, `<HOLD>` 0, a normal loan for firms, a better rule for retraining, the core defined | Reviews of round four; tested with two industries, two professions and a bank (data model, section 5) |
| 2027-01-01 | The government does not react to a change: fixed welfare rules, purchases and jobs. Help is a separate experiment. `<PRICE PULL>` is off | Owner: we want to check the response of the economy itself |
| 2027-01-01 | So the price level stops moving after a permanent change, but may stay at a new level. This replaces the earlier "anchored" in M31 | Follows from the decision above |
| 2027-01-01 | Tax rates still follow the debt slowly, towards a fixed goal | Owner agreed with Claude's suggestion: with frozen rates nothing holds prices |
| 2027-01-01 | Third revision of the rules, after the third round of reviews: tightness between 0 and 1, people hold on to jobs in bad times, `<HOLD>`, slow buying of machines, a start that is calculated, the household closes its gap before shopping, a full table of flows **Changed later in parts, by the fourth revision and the core.** | Owner: "fix all". Tested in a tiny model with machines (data model, section 5) |
| 2027-01-01 | The debt goal alone stops prices from sliding, but does not bring them back. So the goal moves with the price level (`<PRICE PULL>`) **Changed later: this is off, because the government does not react.** | Needed to carry out the owner's decision M31. Claude had wrongly said that the fixed goal is enough |
| 2027-01-01 | A simpler core: retraining costs only time; no homes, rent, retired people or pensions | Owner agreed, after the review of the core |
| 2027-01-01 | Other corrections after that review: nobody stops looking in the core, training is not a reward, the price of a shortage fades, income support at 0.7, a change of taste does not touch needs, a conclusion about technology says nothing about the level of unemployment | Reviews and a test with 1,000 single people ([core example](core.md)) |
| 2027-01-01 | The model does not need to describe the world accurately; it needs to be good enough to estimate the influence of changes and shocks | Owner's decision |
| 2027-01-01 | The three tests of "ends well" (REQ-86): hardship, people with a job, and what the poorest fifth can buy | Owner: "Trust you. Go" |
| 2027-01-01 | The start can correct only the mix of professions in the recipes, not their size; and other corrections listed in the [core example](core.md) | Found by working out the example |
| 2027-01-01 | The core and the order of adding the other parts (1.10a) | Owner agreed with Claude's suggestion |
| 2027-01-01 | The economy normally starts with 5% unemployment; the user can set another value, and tests cover 3% to 8% | Owner agreed with Claude's suggestion |
| 2027-01-01 | Technology stays in the background: it lowers the work needed for each unit, and does not raise pay directly. There is no setting for a direct share of the gain (M33). How many jobs remain in total is a result | Owner's decision, against Claude's suggestion to make it a setting |
| 2027-01-01 | After a permanent change, unemployment and the split between wages and profit may settle at a new level. The general price level stays anchored (M31) **Changed later: the price level may settle at a new level too.** | Owner agreed with Claude's recommendation: otherwise the rules decide the ending in advance |
| 2027-01-01 | Second revision of the rules: wages, margin, tax rule, household budget, retraining, debts of an industry, order of the month, settings table | Written exactly as tested in a tiny model where a test was possible |
| 2027-01-01 | Experience is spread evenly in every profession, and juniors are not a separate problem in the model. Dismissal is at random; a change cannot aim at a range of experience | Owner's decision |
| 2027-01-01 | Experience is a linear scale: a senior costs twice as much as a beginner and is worth twice as much (M27). Replaces the proposal of separate junior and senior work | Owner's decision |
| 2027-01-01 | One firm stands for a whole industry. Competition becomes a number per industry; a "new firm" becomes new capacity or a new product | Owner: each firm represents the whole |
| 2027-01-01 | Intelligence and education are in the model. Intelligence is called *learning ability* and does only that; education is built up and can be paid for | Owner asked for both; the form is Claude's proposal |
| 2027-01-01 | A new technology is a new recipe, adopted automatically or by the firm's own choice | Claude's proposal to support both; the owner answered "good" |
| 2027-01-01 | The rules were revised after ten reviews: normal movement, resting point, price anchor, financing before wages, separate luck for each person | [Reviews](reviews.md); owner asked to add what Claude agrees with |
| 2027-01-01 | Products stand on a scale from necessity to luxury. This changes the approved data model: necessity replaces "extra", "can be cut" and "reaction to income" | Owner: bread is not like wine or a vacation |
| 2027-01-01 | Prices are a result. A setting says how much of a change in cost reaches the price, and it rises with competition **Changed later: only for savings from a new recipe; wages and materials reach the price in full.** | Gap found by the owner's question; the addition was agreed by the owner |
| 2027-01-01 | A thin screen in Streamlit on top of a pure Python engine with a terminal command. No Electron and no desktop GUI; JavaScript only if it becomes a public tool | Recommended by Claude, agreed by the owner |
| 2027-01-01 | The full spec stays a draft. Each chapter is discussed before approval, and the backlog waits | Owner: "we have a long way to go before the backlog" |
| 2027-01-01 | Our own model in Python, not an extension of BeforeIT | Recommended by Claude, agreed by the owner: according to our research BeforeIT has no professions and no individual household wealth, which are the heart of this model |
| 2027-01-01 | **Section 0 (intent) and the data model are approved.** Items marked provisional or proposed are approved as a starting point, and are still to be checked while building | Owner: "I approve it" |
| 2027-01-01 | Agreed: time passes for people (with a switch); ownership of firms at the start is one dial; new firms open after months of high profit or unmet demand; the cost of retraining is divided by a setting **Changed later: an industry grows when demand needs it (REQ-43, 45).** | Proposed by Claude, agreed by the owner (M1, M12, M16, M17) |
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
