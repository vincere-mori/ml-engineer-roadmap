# ![ML Engineer Roadmap 2027](assets/cover.svg)

<div align="center">

[Русский](README.md) / **English**

[Map](#map) / [Chapters](#sections) / [Free books](docs/en/11_resources.md#free-books) / [FAQ](docs/en/notebooks.md)

</div>

If you know basic Python, try building a model for a store. The team can call a hundred customers per shift. You decide who makes the list and what happens when the morning order file is late.

## Where to start

> [!TIP]
> **[Chapter 1. Count each order once](docs/en/01_foundations.md)**
>
> Run the example in a browser. What happens if two copies of the same order disagree on the amount?

Already trained a few models? In the [call list review](docs/en/review.md), changing one sort key puts 54 different people on the list. For mid-level interview practice, try the **Code review** exercise at the end of each hands-on chapter.

## Map

![ML roadmap. Python, math and training data lead into model selection, project work, deployment and interviews. Dashed lines show where to revisit a decision.](assets/map.en.svg)

## Sections

Already comfortable with tables? Try [rebuilding what the store knew on Monday](docs/en/03_data.md#which-orders-count). After chapter 4 you can jump to the [bike rental project](docs/en/10_projects.md) or follow the chapters in order.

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

## Two experiments

[Compare digits](docs/en/02_math.md#which-digit-is-closer) / [Notebook](lab/digits.en.ipynb) / [Churn prediction](lab/README.en.md#2-churn-prediction) / [Experiment log](PROGRESS.en.md)

<details>
<summary><strong>Which course should I start with?</strong></summary>
<p></p>

| If you want to | Start here |
| --- | --- |
| Brush up on Python | [Think Python](https://allendowney.github.io/ThinkPython/). Focus on loops, functions and dictionaries |
| Work with tables | Try the [pandas tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html) and write queries in your browser with [SQLBolt](https://sqlbolt.com/) |
| Practice fitting models | [Inria's scikit-learn course](https://inria.github.io/scikit-learn-mooc/) has exercises with worked solutions |
| Deploy a model | Follow [ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) through [used car prices](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/02-regression) and [deployment with Docker](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/05-deployment) |

</details>

<details>
<summary><strong>What could I build on my own?</strong></summary>
<p></p>

| Area | Project idea |
| --- | --- |
| Tabular data | Compare a linear model with CatBoost. Which gives better calibrated probabilities? |
| Time series | Forecast a week of sales. Can you beat repeating last week's numbers? |
| Computer vision | Fine-tune a model on your photos, then test it on pictures from a different camera |
| Recommendations | Calculate Recall@10 separately for new and returning readers |
| Language models | Compare keyword search and embeddings on queries that include product codes |
| ML infrastructure | Interrupt a daily job and resume it without sending the same results twice |

</details>

## 12-month plan

<details>
<summary><strong>How can I fit this around work?</strong></summary>
<p></p>

| Months | Aim for |
| --- | --- |
| 1-3 | [Build a training set](docs/en/03_data.md) from several tables using SQL and pandas |
| 4-6 | [Compare a model with a simple rule](docs/en/04_classical_ml.md) on the same held-out data and [log the result](PROGRESS.en.md) |
| 7-9 | Try [image classification with fast.ai](https://course.fast.ai/Lessons/lesson1.html) or [run a prediction job on a schedule](docs/en/07_mlops.md) |
| 10-12 | Ask a friend to run [your project](docs/en/10_projects.md) using just the README. See where they get stuck |

</details>

## Interview practice

[61 questions with answer notes](interview/questions.md) / [Eight design cases](interview/interview.md#ml-system-design-cases) / [Seven coding tasks](interview/interview.md#ml-coding-tasks)

<details>
<summary><strong>What might an interviewer ask about my project?</strong></summary>
<p></p>

- [ ] What did you know at prediction time? Show a row that would leak the answer.
- [ ] Why did you split the data that way?
- [ ] What was your baseline? Where did it beat your model?
- [ ] Which errors matter most to the person using the prediction?
- [ ] If today's input file were empty, who would notice before the result went out?

</details>

Building an app around a language model? Try the [AI Engineer Roadmap](https://github.com/vincere-mori/ai-engineer-roadmap/blob/main/README.en.md).

## Salaries

[Chapter 9](docs/en/09_career.md#salaries) includes historical salary ranges for Russia, job boards and an example of an entry-level resume.

## Contributing

[Report a broken link](https://github.com/vincere-mori/ml-engineer-roadmap/issues/new/choose) or read the [contribution guide](CONTRIBUTING.en.md).

[![Stars](https://img.shields.io/github/stars/vincere-mori/ml-engineer-roadmap?style=social)](https://github.com/vincere-mori/ml-engineer-roadmap/stargazers) If this helped, leave a star

[CC BY-SA 4.0](LICENSE)
