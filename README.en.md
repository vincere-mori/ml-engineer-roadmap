# ![ML Engineer Roadmap 2027](assets/roadmap.svg)

<div align="center">

[Русский](README.md) / **English**

[Start](#where-to-start) / [Sections](#sections) / [12-month plan](#12-month-plan) / [Free resources](docs/en/11_resources.md) / [ML Coach](#ml-coach-interview-trainer)

</div>

**How do you train a model and decide whether to ship it?** Start with digit recognition. Then build a churn prediction service, check for leakage and recover from a failed release.

## Where to start

- **First project.** Run [digit recognition](lab/README.en.md). New to Python? Try the [free tutorial](https://docs.python.org/3/tutorial/).
- **Already work with data?** Start with [churn prediction](lab/churn.py) and [feature checks](docs/en/03_data.md).
- **Interview coming up?** Try the [checklist](#interview-checklist), [system design exercises](docs/en/08_system_design.md) and [salary ranges](#salaries).
- **Building an LLM app?** The [AI Engineer Roadmap](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/README.en.md) covers RAG and agents.

## Two experiments

[Explore mistakes in marimo](docs/en/notebooks.md) / [Google Colab, RU](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb) / [Free books](docs/en/11_resources.md#free-books)

| Task | Baseline | Model |
| --- | --- | --- |
| [Recognize a digit](lab/digits.py) | Nearest centroid, 88.89% | **SVM, 98.61%** |
| [Select 100 customers](lab/churn.py) | **Recency, 70%** | Group risk, 67% |

The first row reports accuracy on 360 held-out images. The second reports churn among 100 selected customers in simulated data. [Reproduce both results and study the errors](lab/README.en.md).

## Sections

Start with chapters 1-4 and 7. Add deep learning and LLMs if relevant to your task. Save results in the [progress log](PROGRESS.en.md).

| # | Topic | Exercise |
| --- | --- | --- |
| 01 | [Python and algorithms](docs/en/01_foundations.md) | Deduplicate an event log |
| 02 | [Math for ML](docs/en/02_math.md) | Estimate a discount's effect |
| 03 | [Data engineering](docs/en/03_data.md) | Build point-in-time features |
| 04 | [Classical ML](docs/en/04_classical_ml.md) | Compare models and select a cutoff |
| 05 | [Deep learning](docs/en/05_deep_learning.md) | Profile PyTorch training |
| 06 | [NLP, LLMs and RAG](docs/en/06_modern_ai.md) | Separate retrieval and generation errors |
| 07 | [MLOps](docs/en/07_mlops.md) | Release and roll back a model |
| 08 | [ML system design](docs/en/08_system_design.md) | Diagnose a data incident |
| 09 | [Careers in Russia](docs/en/09_career.md) | Match experience to openings |
| 10 | [Portfolio](docs/en/10_projects.md) | Report an experiment and its limits |
| 11 | [Free courses and books](docs/en/11_resources.md) | Pick a resource for your task |

## 12-month plan

Allow 15-20 hours a week. The axis shows months in 2027. If you focus on tabular ML, swap the LLM block for time series and forecasting.

| Period | What to show in a churn prediction project |
| --- | --- |
| January - March | A [feature table](docs/en/03_data.md) as of prediction time. Adding future events leaves past rows unchanged. |
| April - June | A [model comparison](docs/en/04_classical_ml.md) and a cutoff based on error costs and call capacity. |
| July - September | A [service](docs/en/07_mlops.md) with a model version, tests and latency measurements under load. |
| October - December | A [failure review](docs/en/08_system_design.md). Detect a broken feature, roll back and verify recovery. |

<details>
<summary>Specialization map</summary>

```mermaid
flowchart TD
    A[Python, SQL and math] --> B[Data and features]
    B --> C[Baseline and validation]
    C --> D[Tabular ML and forecasting]
    C --> E[Recommendations and search]
    C --> F[Deep learning, CV and NLP]
    D --> G[Serving and monitoring]
    E --> G
    F --> G
    G --> H[System design and project review]
```

</details>

<details>
<summary>2027 calendar</summary>

```mermaid
gantt
    title Study plan for 2027
    dateFormat  YYYY-MM-DD
    axisFormat  %m

    section Foundations
    Python and algorithms          :a1, 2027-01-01, 45d
    Math and statistics            :a2, 2027-01-01, 60d

    section Data
    SQL and Pandas                 :b1, after a1, 30d
    Spark and Airflow              :b2, after b1, 30d

    section ML
    Model and validation           :c1, after b1, 75d
    Deep Learning with PyTorch     :c2, after c1, 75d
    NLP, LLM, RAG                  :c3, after c2, 60d

    section MLOps
    Docker, FastAPI, MLflow, CI/CD :d1, after c2, 45d
    Load tests and rollback        :d2, after d1, 30d

    section Practice
    ML System Design               :d3, 2027-10-01, 30d

    section Career
    Pet projects and GitHub        :e1, 2027-02-01, 300d
    Applications and interviews    :e2, 2027-07-01, 180d
```

</details>

## Interview checklist

- [ ] Write a Python function, explain its complexity and test edge cases.
- [ ] Build SQL features for a given date and catch duplicate rows after a join.
- [ ] Justify the split, metric and baseline. Show an example of leakage.
- [ ] Compare logistic regression with boosting. Explain why the decision threshold can change at the same ROC-AUC.
- [ ] For DL roles, write a PyTorch training loop and diagnose a rising loss.
- [ ] For LLM roles, separate retrieval from generation errors and measure latency and cost.
- [ ] Demonstrate a reproducible run, tests, a monitoring chart and a rollback.
- [ ] Walk through a project failure and show how the fix was verified.

## ML Coach: interview trainer

ML Coach runs mock interviews in English and Russian. Practice with [61 questions](plugins/ml-roadmap/skills/ml-coach/references/questions.md) and [system design cases](plugins/ml-roadmap/skills/ml-coach/references/interview.md) in an agent that supports `SKILL.md`.

Try "Give me a data leakage case. Ask one question at a time, then make a plan for the next week."

### Install

Copy this and send it to your agent:

```
Install the ML Coach skill following these instructions: https://raw.githubusercontent.com/vincere-mori/ml-engineer-roadmap/main/INSTALL.md
```

See [INSTALL.md](INSTALL.md) for agent-specific instructions.

<details>
<summary>Install manually</summary>

**Claude Code**, inside a session:

```
/plugin marketplace add vincere-mori/ml-engineer-roadmap
/plugin install ml-roadmap@ml-engineer-roadmap
```

**Codex** (and other agents with skills), in a terminal:

```bash
git clone --depth 1 https://github.com/vincere-mori/ml-engineer-roadmap.git
mkdir -p ~/.agents/skills && cp -r ml-engineer-roadmap/plugins/ml-roadmap/skills/ml-coach ~/.agents/skills/
```

</details>

## Salaries

Historical ranges for 2025-2026. The source provides no 2027 forecast.

All figures in thousands of RUB.

| Location | Junior | Middle |
| --- | ---: | ---: |
| Moscow | 104-181 | 200-300 |
| St Petersburg | 90-147 | 180-250 |
| Regions | 70-122 | 128-200 |
| Remote | 61-150 | 150-260 |

| Location | Senior | Lead / Architect |
| --- | ---: | ---: |
| Moscow | 290-400 | 375-550 |
| St Petersburg | 300-420 | 380-442 |
| Regions | 296-346 | 365-528 |
| Remote | 275-400 | 320-460 |

From the [Habr Education ML engineer profile](https://edu.habr.com/professions/ml-inzhener), checked in December 2026. The source table does not specify whether the figures are before or after tax and has no separate intern row.

To compare an offer, check listings for your role, city and work arrangement on [Habr Career](https://career.habr.com/vacancies), [getmatch](https://getmatch.ru) and [hh.ru](https://hh.ru).

### Where to look

Compare roles that solve the same problem. Look at retailers and marketplaces for demand forecasting, search and recommendation teams for ranking, banks and payment services for fraud detection. See [career planning](docs/en/09_career.md) for a sample job review.

## Contributing

Found a dead link, an outdated tool, or know a great resource that's missing? Open an [issue](https://github.com/vincere-mori/ml-engineer-roadmap/issues/new/choose) or send a PR, see [CONTRIBUTING.en.md](CONTRIBUTING.en.md). Links are checked automatically once a month.

## License

The text is licensed under [CC BY-SA 4.0](LICENSE): you can copy, translate and remix it, just credit this repo and keep the same license.
