# ML engineering lab

[Roadmap](../README.en.md) / [Русский](README.md) / [Who gets a call tomorrow?](../docs/en/review.md)

Start with [digits in chapter 2](../docs/en/02_math.md#which-digit-is-closer) or jump to [churn prediction](#2-churn-prediction).

**[Open in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb)** / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm) / [Save a copy](../docs/en/notebooks.md#saving-your-work)

## Coding exercises

1. [The same order arrived twice](../docs/en/03_data.md#the-same-order-arrived-twice) in chapter 3
2. [A call list with opt-outs](../docs/en/04_classical_ml.md#a-call-list-with-opt-outs) in chapter 4
3. [Retraining before each shift](../docs/en/07_mlops.md#retraining-before-each-shift) in chapter 7

These are exercises 4-6 in [Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb#scrollTo=snapshot-task) and molab. Complete 4 and 5 before `backtest`.

To work locally, edit [practice.py](practice.py). [Run the tests](../docs/en/notebooks.md#coding-exercises)

<details>
<summary><strong>Get the project</strong></summary>
<p></p>

These three exercises use only the Python 3.11+ standard library.

Clone once, then run the commands from the `ml-engineer-roadmap` directory.

```bash
git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
cd ml-engineer-roadmap
```

</details>

## 1. Digit recognition

[Preview the notebook on GitHub](digits.en.ipynb)

Try matching scikit-learn with NumPy. Build a digit template, classify the test images, then find a mistake the SVM made. Each exercise comes with a check, a hint and a worked solution.

[Digits](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) contains 1,797 handwritten digits, each an 8 by 8 image. The baseline averages training images within each class. It predicts the digit with the nearest average image by Euclidean distance.

```bash
python -m pip install scikit-learn
python lab/digits.py
```

The [script](digits.py) holds out a stratified 20% sample. Both models train on the same 1,437 remaining images with the split fixed at `random_state=127`.

| Method | Correct | Accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Nearest centroid | 320/360 | 88.89% | 0.8887 |
| SVM, RBF, C=5 | **355/360** | **98.61%** | **0.9859** |

The SVM made five errors. Three eights became ones, another eight became a nine and one nine became a five. Plot them beside the average digits. What does a single centroid per class miss?

Measured with Python 3.12 and scikit-learn 1.9.0. The split is by image. Testing on previously unseen writers requires writer IDs and a group split.

**[Return to the distance exercise](../docs/en/02_math.md#which-digit-is-closer)**

## 2. Churn prediction

Each morning a store selects 100 customers to call. Some purchases reach the database late. Rank customers by their risk of making no purchase in the next 30 days.

### Run

From the repository root, using Python 3.10+ and its standard library.

```bash
python lab/churn.py
python -m unittest discover -s lab
```

### Experiment

The [script](churn.py) simulates 210 days of orders for 2,000 fictional customers. Each customer has a fixed purchase probability. Events can arrive up to two days late. The generator uses `seed=127`.

At the start of day `t`, keep only purchases from the preceding 90 days that have already arrived. Exclude customers with no known purchase in that window. Use future events only for labels.

| Day | Role | Purchase days used for labels |
| --- | --- | --- |
| 90 | Train | 90-119 |
| 130 | Validation | 130-159 |
| 180 | Test | 180-209 |

Compare two ranking methods.

- **Recency.** Rank customers by days since their last purchase, longest first.
- **Learned groups.** Group by recency (14 days or less vs longer) and purchase count (1, 2, 3, 4, 5, 6 or more). Estimate risk as `(churned + 1) / (total + 2)` per group. Use 0.5 for unseen groups.

Break ties by ascending customer ID. Precision@100 is the fraction of the top 100 customers who made no purchase during the next 30 days.

| Split | Customers | Churn | Recency | Groups |
| --- | ---: | ---: | ---: | ---: |
| Validation | 1,767 | 26.7% | 64% | 62% |
| Test | 1,769 | 27.5% | 70% | 67% |

Recency won on both dates in this run. Bucketing loses the distinction between 15 and 80 days of inactivity. Check how many customers tie at the cutoff. Two snapshots cannot tell us which method works best for a real store.

### Exercises

1. Remove the `received` filter locally. Run the [tests](test_churn.py), diagnose the failure and restore the filter.
2. Compare recency boundaries on validation. Generate another future period for a fresh final check, including a complete label window.
3. Add 7-day and 30-day order counts. Compare with [logistic regression from chapter 4](../docs/en/04_classical_ml.md#who-gets-a-call) on the same dates.
4. Explain why high risk does not imply a call will help. Design a [control group](../docs/en/02_math.md#did-the-discount-work).

[Features](../docs/en/03_data.md) / [Choosing a metric](../docs/en/04_classical_ml.md) / [Release](../docs/en/07_mlops.md)

**[Choose the call list in chapter 4](../docs/en/04_classical_ml.md#who-gets-a-call)**
