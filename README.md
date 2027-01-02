# AI Economy Simulator

A simulator, now being built, of how a **change** spreads through a stable economy: through jobs, household income, wealth, purchasing power and prices. Artificial intelligence is the use case that started the project; the model itself knows nothing about it, and an earthquake or a change in taste is an equally valid change.

## Research question

Under which conditions does a change end well or badly, and for whom? For example, when AI changes the demand for labor unevenly across professions. A young worker with limited savings and a veteran worker with income-producing assets can face the same employment shock yet experience very different outcomes.

## Modeling approach

- Model households by labor income, liquid savings, income-producing assets, debts, age, occupation, skills and adaptability.
- Start with an abstract, stable economy and introduce a change in a cause, such as the work needed for a product, never in a result such as unemployment.
- Allow households and firms to respond through consumption, savings, retraining, hiring and investment.
- Model feedback through demand, supply, prices, profits, income and asset values.
- Maintain stock-flow consistency and test assumptions using multiple scenarios and sensitivity analysis.

Existing economic models were compared first; the decision is an own model in Python. It does not assume that a change causes mass unemployment, growth or falling prices.

## Documents

- [Research intent (Hebrew, PDF)](docs/AI_Economy_Model_Intent_HE.pdf)
- [Deep research prompt (Hebrew)](docs/AI_Economy_Deep_Research_Prompt_HE.txt)
- [Deep research report (Hebrew)](docs/AI_Economy_Deep_Research_Report_HE.md)
- [Spec](docs/spec.md), [data model](docs/data_model.md), [input model](docs/input_model.md), [the core example](docs/core.md), [new products and policies](docs/extensions.md), [glossary](docs/glossary.md) and [backlog](docs/backlog.md)
- [Reviews of the spec](docs/reviews.md)
- [How we develop](docs/methodology.md)

## Development setup

The virtual environment stays on your computer in `env/`; only the requirements files are in git.

```bash
python3 -m venv env
env/bin/python -m pip install -r requirements-dev.txt
```

On Windows: `python -m venv env`, then `.\env\Scripts\python.exe -m pip install -r requirements-dev.txt`.

## Try it

What exists so far calculates the start of a small, invented economy and prints it. It also runs one month in which nothing changes, and shows what each group receives and pays. On Windows:

```powershell
.\env\Scripts\python.exe -m economy show-start examples/core/economy.yaml
.\env\Scripts\python.exe -m economy show-month examples/core/economy.yaml
```

On Linux or macOS use `env/bin/python`. `show-month` runs one month, in which nothing moves: that is the test that the economy can stand still. Copy the example file, change a number and run it again. A wrong file is refused, with the line. Some economies are refused because they cannot stand still; the message says why, and what may help.

Speeds and strengths of the rules are [settings](docs/spec.md#114-settings). To change some, add `--settings examples/core/settings.yaml`.

The tests: `.\env\Scripts\python.exe -m pytest -q`

## Roadmap

1. Survey existing research and write the spec (done for the first epics).
2. Build the abstract model, with no real data (now).
3. Fill it with the data of a real economy.
4. Publish results with uncertainty and limitations.

## Project status

Epic 1 has started: a small economy that stands still. There is no working simulator yet. No calibrated model or economic forecasts are available yet.

[Project website](https://avisalmon.github.io/AI-Economy-Simulator/)
