# ![ML Engineer Roadmap 2027](assets/roadmap.svg)

<div align="center">

[Русский](README.md) / **English**

[Chapters](#sections) / [Free books](docs/en/11_resources.md#free-books) / [FAQ](docs/en/notebooks.md)

</div>

A self-study guide for your first machine learning job. You'll use handwritten digits to see how classifiers make mistakes, then work with a store's order history to decide which customers to call.

## Where to start

> [!TIP]
> **[Start with chapter 1. Python and your first tests](docs/en/01_foundations.md)**
>
> A store imported the same orders twice. Work out yesterday's sales in a single Python cell. You can run it in your browser.

Already comfortable with Python? Try [recognizing digits by distance](docs/en/02_math.md#which-digit-is-closer). If you work with SQL, see whether you can [rebuild what the store knew on Monday](docs/en/03_data.md#which-orders-count).

## Sections

| Chapter | What you'll try |
| --- | --- |
| [01. Python](docs/en/01_foundations.md) | Count each order once |
| [02. Math for ML](docs/en/02_math.md) | Pick the closer digit |
| [03. Preparing data](docs/en/03_data.md) | Count purchases without using future data |
| [04. Comparing models](docs/en/04_classical_ml.md) | Choose a list for the call center |
| [05. Neural networks](docs/en/05_deep_learning.md) | Fit a network to 32 images |
| [06. Language models](docs/en/06_modern_ai.md) | Find out why the assistant gave a bad answer |
| [07. MLOps](docs/en/07_mlops.md) | Reproduce the churn scores in a clean environment |
| [08. System design](docs/en/08_system_design.md) | Decide whether to send the morning list |
| [09. Your first ML job](docs/en/09_career.md) | Describe a project in two sentences |
| [10. Portfolio](docs/en/10_projects.md) | Predict tomorrow's bike rentals |
| [11. Courses and books](docs/en/11_resources.md) | Find a chapter to read next |

The first four chapters cover what you need for a project with tabular data. If that's your goal, you can jump to [bike rentals](docs/en/10_projects.md) after chapter 4. Come back to [reproducible runs](docs/en/07_mlops.md) when you have a forecast to share.

## Two experiments

Each exercise is linked from the chapter where you'll need it. To repeat a run, open the [digit notebook with plots](lab/digits.en.ipynb) or the [store experiment](lab/README.en.md#2-churn-prediction). Both work on a CPU.

<details>
<summary><strong>Which course should I use alongside the guide?</strong></summary>

Try [Inria's scikit-learn course](https://inria.github.io/scikit-learn-mooc/) if you'd like exercises with solutions. For a project you can follow from data preparation through deployment, try [ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp).

If you want to build an application around an existing language model, use the [AI Engineer Roadmap](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/README.en.md).

</details>

## 12-month plan

<details>
<summary><strong>A suggested pace if you're studying alongside work</strong></summary>

| Months | Focus | A useful stopping point |
| --- | --- | --- |
| 1-3 | Python, SQL and data preparation | A test that catches duplicate or late orders |
| 4-6 | Models, validation and metrics | A baseline comparison on a date you kept aside |
| 7-9 | A specialization and a project | A run someone else can reproduce |
| 10-12 | Deployment and interview practice | A demo, a failure you can explain and a recovery plan |

Keep an [experiment log](PROGRESS.en.md). If you already have a project, use these milestones to decide what to work on next.

</details>

## Interview practice

[61 questions with answer notes](interview/questions.md) / [Eight design cases](interview/interview.md#ml-system-design-cases) / [Seven coding tasks](interview/interview.md#ml-coding-tasks)

<details>
<summary><strong>What should I be able to explain about my own project?</strong></summary>

- What did you know at the time of prediction? Show a row that would leak the answer.
- How did you choose a baseline? Where did it beat your model?
- Which errors matter most to the person using the prediction?
- If today's input file were empty, who would notice before the result went out?

</details>

## Salaries

[Chapter 9](docs/en/09_career.md#salaries) includes historical salary ranges for Russia, job boards and an example of an entry-level resume.

## Contributing

[Report a broken link](https://github.com/vincere-mori/ml-engineer-roadmap/issues/new/choose) or read the [contribution guide](CONTRIBUTING.en.md).

[![GitHub stars](https://img.shields.io/github/stars/vincere-mori/ml-engineer-roadmap?style=social)](https://github.com/vincere-mori/ml-engineer-roadmap/stargazers) If this roadmap helped you, give it a star on GitHub.

[CC BY-SA 4.0](LICENSE)
