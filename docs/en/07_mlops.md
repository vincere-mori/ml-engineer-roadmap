# 7. Running a model again

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/07_mlops.md)

> **Exercise** / [Reproduce the churn scores in a clean environment](#a-clean-run)

Imagine a teammate has to run your forecast tomorrow morning. They can read the repository, but they can't see the packages on your laptop or the cells you ran out of order. Try following your own instructions in a clean environment.

## A clean run

Use [the churn lab](../../lab/README.en.md#2-churn-prediction). If you need a copy, follow [the setup commands](03_data.md#run-the-store-example). From the repository root, run `python lab/churn.py` once and keep the output.

Create a fresh environment using Python 3.10 or later. Choose a different directory name if `.venv-check` already exists.

```bash
python -m venv .venv-check
```

Call the interpreter directly. No activation step is needed.

**Windows PowerShell**

```powershell
.\.venv-check\Scripts\python.exe lab\churn.py
```

**macOS and Linux**

```bash
.venv-check/bin/python lab/churn.py
```

For day 180, record the customer count and both precision scores in each run. If all three match, can you guarantee the operators would call the same people?

<details>
<summary><strong>Check both runs</strong></summary>
<p></p>

Both runs should show 1,769 customers, 70% for `recency` and 67% for `learned`. This example uses only the standard library.

Two different lists can score 70%. In [precision_at_k](../../lab/churn.py), print `top` after sorting and compare the IDs across runs. When scores tie, the smaller ID comes first. Record that rule alongside the model.

</details>

## Retraining before each shift

Until now the model trained on day 90. The store wants to retrain before every shift. Compare that policy with recency on days 130 and 180, with 100 calls per shift.

**[Solve in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb#scrollTo=backtest-task)** / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm) / exercise 6 `backtest`

<details>
<summary><strong>Implement <code>backtest</code> and run the tests</strong></summary>
<p></p>

Implement `backtest(orders, day, k, as_of)`. Reuse the [snapshot from chapter 3](03_data.md#the-same-order-arrived-twice) and the [call list from chapter 4](04_classical_ml.md#a-call-list-with-opt-outs). Orders arrive up to two days late.

1. Training takes 90 days of history, 30 days for outcomes and two days for late arrivals. Find the latest training cutoff available at the start of `day`. Raise `ValueError` if `day < 122` or `as_of < day + 32`.
2. Train with `fit` at that cutoff. Label training rows with `churned` using only orders received before `day`. Rank customers on the morning of the shift. Use `shortlist` with no exclusions for the model. For the baseline, sort by decreasing age, then increasing ID.
3. Evaluate using orders received before `as_of`. Return `(baseline_hits, model_hits, customers_only_on_model_list)` as three counts. A hit means the customer made no purchase in the next 30 days.

To [work locally](notebooks.md#coding-exercises), edit [lab/practice.py](../../lab/practice.py) and run this from the project root.

```bash
python lab/check_practice.py Backtest
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

On day 130 the latest training cutoff is day 98. Rebuild features as of that morning. Orders arriving later can inform the labels but must stay out of those features.

</details>

<details>
<summary><strong>Check the code and interpret the result</strong></summary>
<p></p>

![Allow 30 days of observation and two days for delivery. Use day 98 for the day 130 shift and day 148 for day 180.](../../assets/windows.en.svg)

```python
def backtest(orders, day, k, as_of):
    if day < 122 or as_of < day + 32:
        raise ValueError(day)

    train_day = day - 32
    known = [o for o in orders if o.received < day]
    train = snapshot(known, train_day)
    risk = fit(train, churned(known, train_day, train))

    rows = snapshot(known, day)
    model = set(shortlist(rows, risk, set(), k))
    baseline = set(sorted(rows, key=lambda u: (-rows[u][0], u))[:k])

    observed = [o for o in orders if o.received < as_of]
    lost = churned(observed, day, rows)
    return len(baseline & lost), len(model & lost), len(model - baseline)
```

With `make_orders()` and `as_of=212` the results are `(64, 69, 39)` and `(70, 56, 59)`. The model trails recency by 14 hits on the second date. The [earlier experiment](04_classical_ml.md) used both a different training date and a different tie-breaker. How would you isolate the effect of retraining?

</details>

</details>

## What to save

Keep plots and error analysis in the notebook. Put feature calculations in one module shared by training and prediction. For a larger example, see the [deployment chapter of ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/05-deployment).

| Keep | Why you might need it |
| --- | --- |
| Prediction date and input snapshot | Orders may be corrected after the run |
| Code revision, settings and dependencies | Find out what changed between runs |
| Fitted transformations and model weights | Apply the same encoding and scaling |
| Customer ID, score and rank | Explain who made the call list |

## Try a release and a rollback

Run the candidate in parallel while operators keep using the old list. Compare overlaps, missing features, runtime and the number of eligible customers. Stop delivery if the inputs are incomplete. Rolling back a model won't bring back a missing file.

Restore the previous model with its transformations, then repeat one prediction. Track input freshness immediately. Check actual churn 30 days later, once the outcome is known.

<details>
<summary><strong>Further reading</strong></summary>
<p></p>

- [MLflow registry](https://mlflow.org/docs/latest/ml/model-registry/)
- [Made With ML](https://madewithml.com/)
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)

</details>

<details>
<summary><strong>Code review</strong> / What if the job crashes after delivery?</summary>
<p></p>

Write the list to a temporary file. Check the date, unique customer count and order before replacing the published file atomically on the same filesystem.

Now let the call center accept a list and lose its acknowledgment. A retry with the same shift ID should return the original receipt. Build a fake receiver that drops the first response. Two requests, one accepted list. An atomic file rename alone can't guarantee that.

</details>

---

**[Chapter 8. ML system design](08_system_design.md)**

[Project options](04_classical_ml.md) / [All chapters](../../README.en.md#sections)
