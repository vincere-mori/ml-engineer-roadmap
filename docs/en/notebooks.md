# FAQ

[All chapters](../../README.en.md) / [Русский](../ru/notebooks.md)

## Getting started

<details>
<summary><strong>Can I skip the first chapters if I know Python and SQL?</strong></summary>

> Try the [historical features exercise](03_data.md). If you can explain which purchases were known at prediction time, continue to [model comparison](04_classical_ml.md).

</details>

<details>
<summary><strong>How much math do I need for the first classifier?</strong></summary>

> Start with averages and distances between vectors. In the [digit notebook](../../lab/digits.ipynb), look for the ten average images. Each pixel is one coordinate. Return to derivatives when you start training a network.

</details>

## Reading the results

<details>
<summary><strong>Why do I get a different score on the digit test?</strong></summary>

> Compare your split with the [notebook](../../lab/digits.ipynb). It uses `random_state=127` and `stratify=y`, with 1,437 training images and 360 test images. Check `C=5` in the SVM and compare the indices of the mistakes.

</details>

<details>
<summary><strong>Is the churn project worth showing if the rule wins?</strong></summary>

> In the [churn lab](../../lab/README.en.md#2-churn-prediction), the rule wins on both dates. Show the comparison, explain which clients moved in the ranking, and describe how you ruled out future purchases. Measuring the effect of calling those clients requires a separate experiment.

</details>

## Running the code

<details>
<summary><strong>How can I change the inputs in Colab?</strong></summary>

> In [Google Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb), choose Runtime, then Run all. A CPU is enough. The notebook labels are in Russian. Change `model` and run that cell and all later cells again.

</details>

<details>
<summary><strong>How do I run marimo locally?</strong></summary>

> GitHub shows the [marimo source](../../lab/explore_digits.py) as plain Python. For the interactive notebook use Git and Python 3.11+. If you already cloned the repository, run just the last two commands from its root.
>
> ```bash
> git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
> cd ml-engineer-roadmap
> python -m pip install marimo numpy pandas scikit-learn matplotlib
> python -m marimo run lab/explore_digits.py
> ```
>
> Replace `run` with `edit` to modify cells. Keep the entire lab directory together.

</details>

---

[All chapters](../../README.en.md)
