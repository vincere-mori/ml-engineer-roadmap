# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo","numpy","matplotlib","pandas","scikit-learn"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    from collections import Counter, namedtuple
    from random import Random

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.datasets import load_digits
    from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
    from sklearn.neighbors import NearestCentroid
    from sklearn.model_selection import train_test_split
    from sklearn.svm import SVC
    return (Counter, Random, namedtuple, SVC, accuracy_score, confusion_matrix, f1_score, load_digits, mo, np, NearestCentroid, pd, plt, train_test_split)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Which digits trip up the classifier?

    Can you match scikit-learn with NumPy? Build a template for one digit, classify 360 images, then find a mistake the SVM made that the simpler model avoided.

    In exercises 4-6, build a call list for a store and test whether it pays to retrain before each shift.

    In molab or `marimo edit`, replace `return None` with your code and press `Ctrl+Enter`. The check below the function updates automatically. Hints and solutions open separately.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Split the data once

    Each row holds 64 pixel values. We keep roughly the same mix of digits in the training and test sets. Both models use this split.
    """)
    return


@app.cell(hide_code=True)
def _(load_digits, train_test_split):
    seed = 127
    x, y = load_digits(return_X_y=True)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, stratify=y, random_state=seed
    )
    (len(y_train), len(y_test))
    return (x_test, x_train, y_test, y_train)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Two ways to recognize a digit

    Each row in `x_train` is an image. The matching entry in `y_train` tells you which digit it is. We’ll use the average images from `NearestCentroid` to check your code.
    """)
    return


@app.cell(hide_code=True)
def _(NearestCentroid, np, x_train, y_train):
    # skip pixels that are black in every training image
    active = x_train.any(axis=0)
    reference = NearestCentroid().fit(x_train[:, active], y_train)

    centers = np.zeros((10, x_train.shape[1]))
    centers[:, active] = reference.centroids_
    return (active, centers, reference,)


@app.cell(hide_code=True)
def _(centers, plt):
    gallery, _axes = plt.subplots(2, 5, figsize=(7, 3))
    for _digit, _ax in enumerate(_axes.flat):
        _ax.imshow(centers[_digit].reshape(8, 8), cmap="gray", vmin=0, vmax=16)
        _ax.set_title(str(_digit))
        _ax.axis("off")

    gallery.tight_layout()
    gallery
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 1. The average eight

    Write `mean_digit`. Given a matrix of `images`, their `labels` and a target `digit`, return a 1D array of mean brightness values, one per pixel. For the eights here you’ll get 64 numbers. The check also tries other digits.
    """)
    return


@app.cell
def _():
    def mean_digit(images, labels, digit):
        return None
    return (mean_digit,)


@app.cell(hide_code=True)
def _(centers, mean_digit, mo, np, x_train, y_train):
    def check_mean_digit():
        images = np.array([[0, 2, 9], [9, 9, 9], [3, 6, 1]])
        result = mean_digit(images, np.array([8, 1, 8]), 8)
        if result is None:
            return 'Replace `return None` and run the function cell.'
        if np.shape(result) != (3,):
            return "The tiny images have three pixels. Expect shape (3,). Check the averaging axis."
        if not np.allclose(result, [1.5, 4, 5]):
            return "Expected [1.5, 4, 5] for the two eights. The middle row is a one."
        for digit in range(10):
            image = mean_digit(x_train, y_train, digit)
            if np.shape(image) != (64,) or not np.allclose(image, centers[digit]):
                return f"Check digit {digit}. Its template differs from the one in the gallery."
        return "Correct. All ten templates match the gallery."

    try:
        feedback_mean_digit = check_mean_digit()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_mean_digit = f"Check your inputs and return type. {type(_err).__name__}: {_err}"

    mo.md(feedback_mean_digit)
    return (feedback_mean_digit,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Start with `labels == digit`. Which rows survive when you use that mask in `images[...]`? Pick the axis that leaves all the columns intact.
        """),
        "Show solution": mo.md(r"""
        ```python
        def mean_digit(images, labels, digit):
            return images[labels == digit].mean(axis=0)
        ```

        Each pixel has its own column. With `axis=0` the selected rows collapse into a single image.
        """),
    })
    return


@app.cell(hide_code=True)
def _(SVC, active, reference, x_test, x_train, y_train):
    baseline = reference.predict(x_test[:, active])
    svm = SVC(C=5).fit(x_train, y_train)
    predictions = {"Nearest centroid": baseline, "SVM": svm.predict(x_test)}
    return (baseline, predictions,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 2. Which template is closest?

    For each image, find the closest template by Euclidean distance. Rows of `templates` are in digit order, starting at 0. Return one row index per image. Take the first index in a tie. The small test uses just three templates.
    """)
    return


@app.cell
def _():
    def predict_digits(images, templates):
        return None
    return (predict_digits,)


@app.cell(hide_code=True)
def _(baseline, centers, mo, np, predict_digits, x_test):
    def check_predict_digits():
        images = np.array([[4, 3], [1, 0], [2, 0]])
        templates = np.array([[0, 0], [2, 0], [4, 4]])
        result = predict_digits(images, templates)
        if result is None:
            return 'Replace `return None` and run the function cell.'
        if not np.array_equal(result, [2, 0, 1]):
            return "Expected [2, 0, 1]. The point [1, 0] is halfway between two templates. Pick the first."
        predicted = np.asarray(predict_digits(x_test, centers))
        if predicted.shape != baseline.shape:
            return "Return a 1D array of 360 predictions for the 360 test images."
        misses = np.flatnonzero(predicted != baseline)
        if len(misses):
            return f"Inspect the distances for x_test[{misses[0]}]. Your prediction differs from scikit-learn."
        return "Correct. All 360 predictions match scikit-learn. How many match the labels?"

    try:
        feedback_predict_digits = check_predict_digits()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_predict_digits = f"Check your inputs and return type. {type(_err).__name__}: {_err}"

    mo.md(feedback_predict_digits)
    return (feedback_predict_digits,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Start with one image. `templates - image` gives the pixel differences for every template. Reduce each row to one distance. What’s the difference between `min` and `argmin`?
        """),
        "Show solution": mo.md(r"""
        ```python
        def predict_digits(images, templates):
            predictions = []
            for image in images:
                distances = np.linalg.norm(templates - image, axis=1)
                predictions.append(np.argmin(distances))
            return np.array(predictions)
        ```

        `axis=1` combines pixels within a template. `argmin` returns the index of the nearest template and breaks ties in favor of the first.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now compare the nearest-centroid classifier with a support vector machine (SVM) on the same images.
    """)
    return


@app.cell(hide_code=True)
def _(accuracy_score, f1_score, pd, predictions, y_test):
    scores = pd.DataFrame([
        {
            "Model": name,
            "Correct": (pred == y_test).sum(),
            "Errors": (pred != y_test).sum(),
            "Accuracy": accuracy_score(y_test, pred),
            "Macro F1": f1_score(y_test, pred, average="macro"),
        }
        for name, pred in predictions.items()
    ]).round(4)
    scores
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Which errors keep coming up?

    Read each row as the true digit and each column as a prediction. We've hidden the diagonal so the correct answers don't drown out rare mistakes. The next plot shows up to six misclassified images.
    """)
    return


@app.cell(hide_code=True)
def _(mo, predictions):
    model = mo.ui.radio(list(predictions), value="SVM", label="Model", inline=True)
    model
    return (model,)


@app.cell(hide_code=True)
def _(model, predictions):
    pred = predictions[model.value]
    return (pred,)


@app.cell(hide_code=True)
def _(confusion_matrix, np, plt, pred, y_test):
    matrix = confusion_matrix(y_test, pred)
    np.fill_diagonal(matrix, 0)

    fig, _ax = plt.subplots(figsize=(6, 4))
    _ax.imshow(matrix, cmap="Blues", vmin=0, vmax=max(1, matrix.max()))
    for _i, _j in zip(*np.nonzero(matrix)):
        _color = "white" if matrix[_i, _j] > matrix.max() / 2 else "black"
        _ax.text(_j, _i, matrix[_i, _j], ha="center", va="center", color=_color)

    _ax.set(xticks=range(10), yticks=range(10), xlabel="Prediction", ylabel="Label")
    _ax.set_title("Mistakes by digit")
    fig.tight_layout()
    fig
    return


@app.cell(hide_code=True)
def _(np, plt, pred, x_test, y_test):
    mistakes = np.flatnonzero(pred != y_test)
    examples, axes = plt.subplots(2, 3, figsize=(7, 4))
    for _ax in axes.flat:
        _ax.axis("off")

    for _ax, _idx in zip(axes.flat, mistakes):
        _ax.imshow(x_test[_idx].reshape(8, 8), cmap="gray", vmin=0, vmax=16)
        _ax.set_title(f"Label {y_test[_idx]}, prediction {pred[_idx]}")

    examples.tight_layout()
    examples
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 3. Where did the SVM do worse?

    Return the positions where the first model (`old`) matched `labels` and the second (`new`) missed. Keep test order. Return an empty list or array if there are no such cases.
    """)
    return


@app.cell
def _():
    def regression_indices(labels, old, new):
        return None
    return (regression_indices,)


@app.cell(hide_code=True)
def _(baseline, mo, np, predictions, regression_indices, y_test):
    def check_regression_indices():
        labels = np.array([8, 1, 4, 7, 6])
        old = np.array([8, 2, 3, 7, 6])
        new = np.array([3, 1, 5, 7, 0])
        result = regression_indices(labels, old, new)
        if result is None:
            return 'Replace `return None` and run the function cell.'
        if not np.array_equal(result, [0, 4]):
            return "Expected positions [0, 4]. Position 1 improved and both models missed position 2."
        if not np.array_equal(regression_indices(labels, old, old), []):
            return "Identical predictions should give an empty list."
        indices = np.asarray(regression_indices(y_test, baseline, predictions["SVM"]))
        if indices.dtype.kind not in "iu" or indices.shape != (1,) or not 0 <= indices[0] < len(y_test):
            return "Expected a single index within the test set."
        i = int(indices[0])
        if baseline[i] != y_test[i] or predictions["SVM"][i] == y_test[i]:
            return "On the full test, check model order and keep the original indices."
        return f"Correct. Index {i}. Label {y_test[i]}, nearest centroid {baseline[i]}, SVM {predictions['SVM'][i]}."

    try:
        feedback_regression_indices = check_regression_indices()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_regression_indices = f"Check your inputs and return type. {type(_err).__name__}: {_err}"

    mo.md(feedback_regression_indices)
    return (feedback_regression_indices,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        The models disagree. Is that enough? Compare each prediction with the labels. Combine the conditions with `&` and look up the positions of `True`.
        """),
        "Show solution": mo.md(r"""
        ```python
        def regression_indices(labels, old, new):
            lost = (old == labels) & (new != labels)
            return np.flatnonzero(lost)
        ```

        The parentheses matter because `&` takes precedence over comparisons. When both models miss, the first condition is false.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Take a look at the mistake. In a new cell, replace `i` in `plt.imshow(x_test[i].reshape(8, 8), cmap="gray")` with the index you found. Which strokes could have confused the SVM?

    To try a different value of `C`, set aside some training examples for validation. If the test errors influence your choices, save a fresh set of images for the final comparison.

    **[Return to the exercise in chapter 2](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/02_math.md)**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The store’s call list

    Solve 4 and 5 in either order. Exercise 6 uses both functions.
    """)
    return


@app.cell(hide_code=True)
def _():
    def run_check(test):
        try:
            message = test()
        except (TypeError, ValueError, IndexError, KeyError, AttributeError, NameError, ZeroDivisionError, NotImplementedError) as error:
            return f"Check your inputs and return type. {type(error).__name__}: {error}"
        return message if message is not None else "Replace `return None` and run the function cell."
    return (run_check,)


@app.cell(hide_code=True)
def _(Counter, Random, namedtuple):
    Purchase = namedtuple("Purchase", "event_id customer day received")


    def make_orders(rng=None):
        if rng is None:
            rng = Random(127)
        orders = []
        for customer in range(2000):
            frequency = rng.choice([0.01, 0.03, 0.09, 0.18])
            for day in range(210):
                if rng.random() < frequency:
                    lag = rng.choice([0, 0, 0, 1, 2])
                    orders.append(Purchase(len(orders), customer, day, day + lag))
        return orders


    def churned(orders, today, customers):
        buyers = {o.customer for o in orders if today <= o.day < today + 30}
        return set(customers) - buyers


    def bucket(row):
        recency, count = row
        return recency > 14, min(count, 6)


    def fit(rows, churn):
        totals = Counter(bucket(row) for row in rows.values())
        losses = Counter(bucket(rows[user]) for user in churn)
        return {group: (losses[group] + 1) / (total + 2) for group, total in totals.items()}
    return (Purchase, bucket, churned, fit, make_orders)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 4. The same order arrived twice

    The register resent an order with a different customer ID today. Should that change yesterday’s report?

    Each row in `orders` is a `Purchase(event_id, customer, day, received)`. The last two fields give the purchase day and the day its record arrived. Return `{customer: (days_since_last_order, order_count)}`.

    Include purchases in the 90 days before `day`, starting on `day - 90`. Both the purchase and the record must predate `day`.

    Count each visible `event_id` once. Raise `ValueError` if the same ID has a different customer or purchase day. Two distinct IDs on the same day count as two orders.

    [Chapter 3](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/03_data.md#the-same-order-arrived-twice)
    """)
    return


@app.cell
def _():
    def snapshot(orders, day):
        return None
    return (snapshot,)


@app.cell(hide_code=True)
def _(Purchase, mo, run_check, snapshot):
    def check_snapshot():
        rows = [
            Purchase(1, 7, 39, 41), Purchase(2, 7, 40, 42),
            Purchase(3, 7, 127, 129), Purchase(4, 9, 129, 130),
            Purchase(5, 9, 130, 130),
        ]
        result = snapshot(rows, 130)
        if result is None:
            return None
        if result != {7: (3, 2)}:
            return f"Only orders 2 and 3 are visible on the morning of day 130. Got {result}."
        if snapshot(rows, 131) != {7: (4, 1), 9: (1, 2)}:
            return "By day 131 the day 40 order has expired and both orders for customer 9 are visible."
        copies = [Purchase(2, 3, 7, 7), Purchase(1, 3, 7, 8), Purchase(1, 3, 7, 7)]
        if snapshot(copies, 10) != {3: (3, 2)}:
            return "Customer 3 placed two different orders on the same day. Only ID 1 was replayed."
        first = Purchase(8, 5, 9, 9)
        for edit in (Purchase(8, 6, 9, 10), Purchase(8, 5, 10, 10)):
            try:
                yesterday = snapshot([edit, first], 10)
            except ValueError:
                return "The correction arrived on day 10. It was invisible at the start of that day."
            if yesterday != {5: (1, 1)}:
                return "Only the original row for ID 8 is visible on day 10."
            try:
                snapshot([first, edit], 11)
            except ValueError:
                continue
            return "Same ID, different customer or purchase day. Expected ValueError."
        if snapshot([Purchase(1, 4, 8, 9)], 99) != {}:
            return "No purchases in the last 90 days. Return an empty dict."
        return "Correct. The replay counted once and the conflict appeared only after the correction arrived."

    feedback_snapshot = run_check(check_snapshot)
    mo.md(feedback_snapshot)
    return (feedback_snapshot,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Filter for what had arrived first. A future correction must not break an earlier report. Measure age from the purchase date.
        """),
        "Show solution": mo.md(r"""
        ```python
        def snapshot(orders, day):
            seen = {}
            rows = {}
            for order in orders:
                if order.received >= day or not day - 90 <= order.day < day:
                    continue

                key = order.event_id
                value = (order.customer, order.day)
                if key in seen:
                    if seen[key] != value:
                        raise ValueError(key)
                    continue
                seen[key] = value

                age = day - order.day
                last, count = rows.get(order.customer, (age, 0))
                rows[order.customer] = (min(last, age), count + 1)
            return rows
        ```

        Reverse the input. Which test catches a policy of always keeping the last copy of an order?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 5. Who gets the first call?

    The top customer opted out. The team still has time for 100 calls. Who gets that last slot?

    `rows` maps customer IDs to `(days_since_last_order, order_count)`. Exclude everyone in `blocked` and return a list of `k` eligible IDs in call order.

    Use the supplied `bucket(row)` to look up a group in `risk`. Use 0.5 for an unseen group. Sort by higher risk, then more days since purchase, then lower ID. Raise `ValueError` if `k <= 0` or too few customers are eligible.

    [Chapter 4](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/04_classical_ml.md#a-call-list-with-opt-outs)
    """)
    return


@app.cell
def _():
    def shortlist(rows, risk, blocked, k):
        return None
    return (shortlist,)


@app.cell(hide_code=True)
def _(mo, run_check, shortlist):
    def check_shortlist():
        rows = {9: (26, 2), 5: (20, 2), 3: (20, 2), 2: (77, 1), 7: (8, 8)}
        risk = {(True, 2): 0.7, (True, 1): 0.3, (False, 6): 0.9}
        result = shortlist(rows, risk, {7, 9}, 3)
        if result is None:
            return None
        if result != [3, 5, 2]:
            return f"Customers 7 and 9 opted out. Expected [3, 5, 2] in that order. Got {result}."
        for data in (rows, dict(reversed(list(rows.items())))):
            if shortlist(data, risk, set(), 3) != [7, 9, 3]:
                return "Check the sort key. Customer 7 has higher risk, 9 has a longer gap, and 3 wins a tie with 5."
        if shortlist(rows, {(True, 1): 0.3}, set(), 2) != [9, 3]:
            return "Only one group has a score. Use 0.5 for the others."
        for k in (-1, 0, 4):
            try:
                shortlist(rows, risk, {7, 9}, k)
            except ValueError:
                continue
            return f"Three customers remain after opt-outs. Expected ValueError for k={k}."
        return "Correct. The list respects opt-outs and stays the same when the input order changes."

    feedback_shortlist = run_check(check_shortlist)
    mo.md(feedback_shortlist)
    return (feedback_shortlist,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        Check where you take the first `k` rows. A tuple sort key can order two numbers descending and the third ascending.
        """),
        "Show solution": mo.md(r"""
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

        Drop the ID from the sort key and reverse the input. Which two customers trade places?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Exercise 6. Should we retrain before each shift?

    The store can call 100 customers a day. Compare the model with a simple recency rule on days 130 and 180. Orders arrive up to two days late.

    Reuse your `snapshot` and `shortlist`. The supplied `churned(orders, cutoff, customers)` returns IDs with no purchase in the 30 days starting on `cutoff`. Pass the snapshot dict as `customers`.

    1. Find the latest training cutoff with 90 days of history, 30 days of outcomes and two days for late arrivals. Raise `ValueError` if `day < 122` or `as_of < day + 32`.
    2. Train with `fit(training_rows, churned_ids)` at that cutoff. Use only orders received before `day` for training labels. On the morning of `day`, select `k` customers with `shortlist` and no exclusions. For the baseline, take `k` by decreasing time since purchase, breaking ties by lower ID.
    3. Use orders received before `as_of` to count customers who churned in the 30 days starting on `day`. Return three counts `(baseline_hits, model_hits, customers_only_on_model_list)`.

    To try it yourself, run `backtest(make_orders(), 130, 100, 212)`.

    [Chapter 7](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/07_mlops.md#retraining-before-each-shift)
    """)
    return


@app.cell
def _():
    def backtest(orders, day, k, as_of):
        return None
    return (backtest,)


@app.cell(hide_code=True)
def _(Purchase, backtest, make_orders, mo, run_check, shortlist, snapshot):
    def check_backtest():
        small = [Purchase(1, 1, 80, 80), Purchase(2, 2, 85, 85)]
        if snapshot(small, 130) is None or shortlist({1: (50, 1)}, {}, set(), 1) is None:
            return "Finish snapshot and shortlist in exercises 4 and 5 first."
        result = backtest(small, 130, 1, 162)
        if result is None:
            return None
        if result != (1, 1, 0):
            return "Both lists should select customer 1. The third count is for people only on the model list."
        small.append(Purchase(3, 1, 159, 161))
        if backtest(small, 130, 1, 162) != (0, 0, 0):
            return "Customer 1 returned on day 159. That changes the score, but the day 130 list was already fixed."
        orders = make_orders()
        for day, as_of in [(121, 212), (180, 211)]:
            try:
                backtest(orders, day, 100, as_of)
            except ValueError:
                continue
            return f"Not enough history or outcomes for day={day}, as_of={as_of}. Expected ValueError."
        for day, k, as_of, expected in [
            (122, 50, 154, (33, 34, 4)), (130, 100, 162, (64, 69, 39)),
            (180, 100, 212, (70, 56, 59)), (151, 50, 212, (30, 32, 2)),
        ]:
            data = orders[::-1] if day == 151 else orders
            actual = backtest(data, day, k, as_of)
            if actual != expected:
                return f"Day {day}, k={k}, as_of={as_of}. Expected {expected}, got {actual}. Check the training cutoff and tie-breaks."
        return "Correct. The model found 5 more churners on day 130 and 14 fewer on day 180. Which list would you use next?"

    feedback_backtest = run_check(check_backtest)
    mo.md(feedback_backtest)
    return (feedback_backtest,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint": mo.md(r"""
        On day 130 the latest training cutoff is day 98. Rebuild features as of that morning. Orders arriving later can inform the labels but must stay out of those features.
        """),
        "Show solution": mo.md(r"""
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

        On day 180 the model trailed the baseline by 14 hits. Try fixing the training cutoff while keeping the tie-break rule. How does the result change?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **[Compare the call lists in the store review](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/review.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
