# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo","numpy","matplotlib","pandas","scikit-learn"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.datasets import load_digits
    from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
    from sklearn.neighbors import NearestCentroid
    from sklearn.model_selection import train_test_split
    from sklearn.svm import SVC
    return (SVC, accuracy_score, confusion_matrix, f1_score, load_digits, mo, np, NearestCentroid, pd, plt, train_test_split)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Which digits trip up the classifier?

    Can you match scikit-learn with NumPy? Build a template for one digit, classify 360 images, then find a mistake the SVM made that the simpler model avoided.

    In `marimo edit`, replace `return None` in each of the three exercises. Run the function cell to update the check below it. You can open a hint without revealing the solution.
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


if __name__ == "__main__":
    app.run()
