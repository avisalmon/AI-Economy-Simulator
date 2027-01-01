# AI Economy Simulator

A research initiative to explore how artificial intelligence and automation may change employment, household income, wealth distribution, purchasing power and the economy as a whole.

## Research question

How does an economy adjust when AI changes demand for labor unevenly across professions and individuals? A young worker with limited savings and a veteran worker with income-producing assets can face the same employment shock yet experience very different outcomes.

## Modeling approach

- Model households by labor income, liquid savings, income-producing assets, debts, age, occupation, skills and adaptability.
- Start with a calibrated baseline economy and introduce occupation-specific shocks to labor demand, wages, productivity and job creation.
- Allow households and firms to respond through consumption, savings, retraining, hiring and investment.
- Model feedback through demand, supply, prices, profits, income and asset values.
- Maintain stock-flow consistency and test assumptions using multiple scenarios and sensitivity analysis.

The initial focus is to compare existing economic models, notably agent-based models, heterogeneous-agent models and task-based automation models, before choosing an implementation. The simulator should not assume that AI necessarily causes mass unemployment, growth or deflation.

## Documents

- [Research intent (Hebrew, PDF)](docs/AI_Economy_Model_Intent_HE.pdf)
- [Deep research prompt (Hebrew)](docs/AI_Economy_Deep_Research_Prompt_HE.txt)
- [Deep research report (Hebrew)](docs/AI_Economy_Deep_Research_Report_HE.md)
- [Spec](docs/spec.md), [data model](docs/data_model.md) and [backlog](docs/backlog.md)
- [Ten reviews of the spec](docs/reviews.md)
- [How we develop](docs/methodology.md)

## Development setup

The virtual environment stays on your computer in `env/`; only the requirements files are in git.

```bash
python3 -m venv env
env/bin/python -m pip install -r requirements-dev.txt
```

## Roadmap

1. Survey existing research, simulation code and datasets.
2. Select a model architecture and calibrate a baseline economy.
3. Build a minimal reproducible simulator.
4. Test scenarios and publish results with uncertainty and limitations.

## Project status

Spec phase: we are defining the simulator and there is no simulator code yet. No calibrated model or economic forecasts are available yet.

[Project website](https://avisalmon.github.io/AI-Economy-Simulator/)
