# 4. Comparing models

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/04_classical_ml.md)

> **Exercise** / [Choose a list for the call center](#who-gets-a-call)

Predicting a car's price is regression. Deciding whether a message is spam is classification. The store has a classification problem with a practical limit. Even if 400 customers look likely to leave, the team can only call 100.

## Who gets a call?

We'll call a customer inactive if they make no purchase in the next 30 days. For a list of 100, the fraction that actually goes inactive is **precision@100**.

In the [churn lab](../../lab/README.en.md#2-churn-prediction), `recency` puts people who haven't bought anything for the longest time first. The `learned` model groups customers by recency and purchase count, then estimates the risk for each group.

On day 130, **64** of the 100 customers picked by the rule went inactive. The model found **62**. Pick one method before opening the results for day 180.

Write down which list you’d send and how many hits you’d give up by picking the other one. Can you tell how many customers a call would bring back?

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Both lists have the same length. What earns a hit here? Did this comparison assign calls to anyone?

</details>

<details>
<summary><strong>See how your choice held up</strong></summary>
<p></p>

I'd keep the rule. It found two more inactive customers on day 130. On day 180 it found 70, compared with 67 for the model.

These counts tell us who went inactive. They don’t measure the effect of a call.

Read [bucket](../../lab/churn.py). Customers with the same number of purchases can get the same score whether their last order was 15 or 80 days ago. Customer ID breaks the tie. I'd inspect who moved across position 100 before trying another algorithm.

</details>

Run `python lab/churn.py` to reproduce the scores. [Setup and tests](03_data.md#run-the-store-example) are in chapter 3. The model fits on day 90, we choose a method on day 130 and use day 180 for the final comparison. If you start tuning against day 180, you'll need another date to evaluate the change.

<details>
<summary><strong>Train logistic regression</strong></summary>
<p></p>

In the [store example](03_data.md#run-the-store-example), a 15-day gap and an 80-day gap can fall into the same group. What if the model got the exact number of days instead?

Create `experiment.py` next to the `lab` directory in `ml-engineer-roadmap`. Run `python -m pip install scikit-learn`.

Each ID in `train` maps to a pair of values, days since the last purchase and purchase count. The set `left` contains the IDs of customers who made no purchase in the next 30 days. Complete `fit_model` so it returns a fitted pipeline that scales the features and trains logistic regression.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from lab.churn import churned, features, make_orders, precision_at_k

orders = make_orders()
train = features(orders, 90)
left = churned(orders, 90, train)

def fit_model(train, left):
    return None
```

Append this check and run `python experiment.py`. You’ll see the day followed by precision@100 for the rule and then for logistic regression. Why use `predict_proba` to rank customers?

```python
model = fit_model(train, left)

def compare(day):
    rows = features(orders, day)
    left = churned(orders, day, rows)
    recency = {user: row[0] for user, row in rows.items()}
    probabilities = model.predict_proba(list(rows.values()))[:, 1]
    scores = dict(zip(rows, probabilities))
    print(day, precision_at_k(recency, left), precision_at_k(scores, left))

if model is None:
    print("Finish fit_model and return the fitted model")
else:
    compare(130)
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Pair each row with a label for the same customer. Iterate over IDs in the same order as the dictionary values. Fit the scaler on day 90 only.

</details>

<details>
<summary><strong>Check the code and scores</strong></summary>
<p></p>

```python
def fit_model(train, left):
    x = list(train.values())
    y = [user in left for user in train]
    model = make_pipeline(StandardScaler(), LogisticRegression())
    return model.fit(x, y)
```

Replace the stub with this function. Add `compare(180)` below `compare(130)` at the same indentation and rerun without tuning.

| Day | Recency | Logistic regression |
| --- | ---: | ---: |
| 130, validation | 64/100 | 71/100 |
| 180, replay | 70/100 | 72/100 |

`predict` gives just two classes. `predict_proba` gives risk scores you can rank. The [scoring code](../../lab/churn.py) breaks ties by customer ID, smaller first.

The lead shrank from seven hits to two. We had already seen day 180 when we chose to try a different model. I’d test on fresh dates before changing the call list.

</details>

</details>

For a follow-up, try gradient boosting with the same features. Use only training labels that were available on the prediction date. Compare models on the same dates.

## A call list with opt-outs

The highest-ranked customer opted out yesterday. Should the team get 99 numbers for a shift with 100 slots?

**[Solve in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb#scrollTo=shortlist-task)** / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm) / exercise 5 `shortlist`

<details>
<summary><strong>Implement <code>shortlist</code> and run the tests</strong></summary>
<p></p>

Implement `shortlist(rows, risk, blocked, k)`. Each customer ID in `rows` maps to `(days_since_last_order, order_count)`. Exclude IDs in the set `blocked`. Return a list of `k` eligible IDs in call order.

Look up the risk by `bucket(row)` from [churn.py](../../lab/churn.py). Use 0.5 for unseen groups. Sort by higher risk, then longer time since purchase, then lower ID. Raise `ValueError` if `k` is nonpositive or there aren't enough eligible people.

To [work locally](notebooks.md#coding-exercises), edit [lab/practice.py](../../lab/practice.py) and run this from the project root.

```bash
python lab/check_practice.py Shortlist
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Check where you take the first `k` rows. A tuple sort key can order two numbers descending and the third ascending.

</details>

<details>
<summary><strong>Check the code and interpret the result</strong></summary>
<p></p>

```python
def shortlist(rows, risk, blocked, k):
    def key(customer):
        row = rows[customer]
        score = risk.get(bucket(row), 0.5)
        return -score, -row[0], customer

    eligible = [user for user in rows if user not in blocked]
    if not 0 < k <= len(eligible):
        raise ValueError(k)
    return sorted(eligible, key=key)[:k]
```

Remove the final ID key and reverse the input order. Which customers trade places? In the [store replay](review.md), dozens of people were affected.

</details>

</details>

## Choosing a metric

| Decision | A useful check |
| --- | --- |
| Fill 100 call slots | Precision among the first 100 |
| Catch as many missed payments as possible | Recall at an acceptable false alarm rate |
| Use a risk score as a probability | Among people scored near 0.7, do roughly 70% leave? |
| Predict daily rentals | Mean absolute error in rides per day |

A good ranking tells you who is likely to leave. To learn whether a call changes their mind, you need a [control group](02_math.md#did-the-discount-work).

<details>
<summary><strong>Which models should I learn first?</strong></summary>
<p></p>

For prices, start with a median and then try linear regression. For spam, try logistic regression. [mlcourse.ai](https://mlcourse.ai/book/topic04/topic4_linear_models_part1_mse_likelihood_bias_variance.html) walks through both the math and the code.

Fit a [shallow tree](https://scikit-learn.org/stable/modules/tree.html) and trace one example to a leaf. Remove the depth limit and compare training and validation scores. Next, try a [random forest and gradient boosting](https://scikit-learn.org/stable/modules/ensemble.html) on the same split. For images, [compare SVM with the nearest centroid](../../lab/digits.en.ipynb).

If a score looks too good, check [common sources of leakage](https://scikit-learn.org/stable/common_pitfalls.html). If each decision carries a different cost, use validation data to [select a threshold](https://scikit-learn.org/stable/modules/classification_threshold.html).

</details>

<details>
<summary><strong>Code review</strong> / What breaks a tie at the cutoff?</summary>
<p></p>

Compare `learned` and `age_tiebreak` in the [ranking code](../../lab/review.py). Which matches your `shortlist` with no opt-outs? Before you run it, write down who you expect to enter the new list.

Count how many names change as well as how many hits you get. What happens if a single operator can only make half the calls?

[Compare the lists and the 20-store replay](review.md)

</details>

---

Pick one branch. To keep working on the store, go straight to [shipping the model](07_mlops.md).

[Neural nets](05_deep_learning.md) / [NLP and RAG](06_modern_ai.md) / [Bike rentals](10_projects.md)

[Back](03_data.md) / [All chapters](../../README.en.md#sections)
