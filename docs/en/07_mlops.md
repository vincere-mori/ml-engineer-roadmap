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
