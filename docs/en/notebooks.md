# FAQ

[All chapters](../../README.en.md#sections) / [Русский](../ru/notebooks.md)

[Running the code](#running-the-code) / [Saving your work](#saving-your-work) / [Coding exercises](#coding-exercises) / [Reading the results](#reading-the-results)

## Getting started

<details>
<summary><strong>How much math do I need first?</strong></summary>
<p></p>

> For [the digit classifier](02_math.md#which-digit-is-closer), start with an average and the distance between two points. Can you tell which of two reference images is closer to a new picture?
>
> Pick up derivatives when you start updating weights. Return to probability when you compare two groups in the [discount experiment](02_math.md#did-the-discount-work).

</details>

<details>
<summary><strong>Which chapters cover tabular data?</strong></summary>
<p></p>

> Start with [features](03_data.md) and [model selection](04_classical_ml.md). Build the [bike rental forecast](10_projects.md), then try [reproducing a run](07_mlops.md). You can leave neural networks and language models for later.

</details>

<details>
<summary><strong>I already write Python. Where are the harder exercises?</strong></summary>
<p></p>

> If you already write Python, start with [90 days of orders](03_data.md#the-same-order-arrived-twice). Then [rank eligible customers](04_classical_ml.md#a-call-list-with-opt-outs) and [test both dates](07_mlops.md#retraining-before-each-shift). For interview practice, [explain why 54 names changed](review.md).

</details>

<details>
<summary><strong>How do I fit this around work?</strong></summary>
<p></p>

> Start with [orders](03_data.md). Spend one evening building a snapshot and the next checking it against SQL. Once the rows agree, [compare two call lists](04_classical_ml.md) and [record the decision](../../PROGRESS.en.md#my-experiment).
>
> Pick one project next. Try the [bike forecast](10_projects.md) or [train a network on digits](05_deep_learning.md). Then [reproduce the run in a clean environment](07_mlops.md).

</details>

## Running the code

<details>
<summary><strong>How do I check my code?</strong></summary>
<p></p>

> In [Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb), choose **Run all** once. Replace `return None` in an exercise and press `Shift+Enter` twice. After each edit, rerun both the function and its check.
>
> In [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm), wait for Python to load. Replace `return None` and press `Ctrl+Enter` in the function cell. The check updates automatically. You can open the hint and the solution separately.
>
> The same shortcut works in a local `marimo edit` session. If the cells are still dimmed, click the yellow run button at the bottom right.

</details>

<details>
<summary><strong>How do I switch models in Colab?</strong></summary>
<p></p>

> [View the plots on GitHub](../../lab/digits.en.ipynb) or [open Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb). Choose **Runtime** and **Run all**.
>
> Under **Which errors keep coming up?**, choose **Nearest centroid** in the `model` field. Run that cell and both plotting cells again. Compare the mistakes with the SVM.

</details>

<details>
<summary><strong>How do I run marimo locally?</strong></summary>
<p></p>

> You'll need Git and Python 3.11 or later. If you already cloned the repository, run just the last two commands from its root.
>
> ```bash
> git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
> cd ml-engineer-roadmap
> python -m pip install marimo numpy pandas scikit-learn matplotlib
> python -m marimo edit lab/explore_digits_en.py
> ```
>
> Switch models above the confusion matrix. The plots will update automatically. Use `run` for a read-only view. [View the Python source](../../lab/explore_digits_en.py).

</details>

<details>
<summary><strong>Why can't Python find lab/churn.py?</strong></summary>
<p></p>

> The instructions assume you're in the folder containing both `README.md` and `lab`. Use `dir` on Windows or `ls` on macOS or Linux to check. If you're already inside `lab`, run `python churn.py`.

</details>

## Saving your work

<details>
<summary><strong>How do I pick up where I left off in Colab?</strong></summary>
<p></p>

> Sign in to [Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb) and choose **File** >> **Save a copy in Drive**. Edit the copy and reopen it from Drive next time. The chapter link always opens the original exercise.
>
> After a runtime reset, your saved code is still there. Use **Runtime** >> **Run all** to recreate the variables.

</details>

<details>
<summary><strong>How do I keep a copy of my solutions in molab?</strong></summary>
<p></p>

> Reloading the **WebAssembly** preview clears your edits. Keep your work open and use a new tab for [the original notebook](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm).
>
> 1. If you have a molab account, click **Sign In**, then **Fork** in the top right.
> 2. Work in your copy. If you started in the preview, paste each function into its matching cell and press `Ctrl+Enter` to check it.
> 3. Bookmark your copy. The roadmap link always opens the original notebook.
>
> No account? Follow the [local marimo instructions](#running-the-code) to open `lab/explore_digits_en.py` on your computer. Paste your functions into the matching cells and press `Ctrl+S`.

</details>

## Coding exercises

[Exercises 4-6 in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb#scrollTo=snapshot-task) / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm)

The last three functions are `snapshot`, `shortlist`, `backtest`. Complete 4 and 5 before `backtest`. In Colab, start with **Run all**.

<details>
<summary><strong>How do I run the same exercises locally?</strong></summary>
<p></p>

> Start with Git and Python 3.11 or newer. Clone the project once.
>
> ```bash
> git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
> cd ml-engineer-roadmap
> ```
>
> Open [lab/practice.py](../../lab/practice.py) and replace `raise NotImplementedError` in the function for the [first exercise](03_data.md#the-same-order-arrived-twice). Save the file and run its checks.
>
> ```bash
> python lab/check_practice.py Snapshot
> ```
>
> Run tests from the `ml-engineer-roadmap` directory. For the other exercises replace `Snapshot` with `Shortlist` or `Backtest`. Omit the name to check all three groups.

</details>

<details>
<summary><strong>Why are the tests green before I’ve written anything?</strong></summary>
<p></p>

> `python -m unittest discover -s lab` checks the finished examples. Run `python lab/check_practice.py Snapshot` for your code. A `NotImplementedError` names a function you still need to fill in. For an `AssertionError`, find the failing method in [the tests](../../lab/check_practice.py) and compare its inputs and expected output with yours.

</details>

<details>
<summary><strong>When am I ready for the next chapter?</strong></summary>
<p></p>

> Change one input and predict the result before you run it. What happens if the top-ranked customer opts out? Add a test and link it in your [log](../../PROGRESS.en.md). If you needed the solution, try writing the function again tomorrow.

</details>

## Reading the results

<details>
<summary><strong>Why is my SVM score different?</strong></summary>
<p></p>

> Check the [split](../../lab/digits.en.ipynb) first. You should have 1,437 training images and 360 test images. Use both `random_state=127` and `stratify=y`.
>
> The SVM uses `C=5`. Compare the indices of the mistakes too. Two classifiers can get the same score while missing different images.

</details>

<details>
<summary><strong>Is a losing model worth showing?</strong></summary>
<p></p>

> Yes, if you can explain the decision. In the [churn example](04_classical_ml.md#who-gets-a-call), the simple rule found 70 inactive customers out of 100 on the test date. The model found 67.
>
> Show [both dates](../../PROGRESS.en.md#example) and one pair of customers the model scored identically. That gives you a reason to keep the rule and a specific idea for the next experiment.

</details>

---

[All chapters](../../README.en.md#sections)
