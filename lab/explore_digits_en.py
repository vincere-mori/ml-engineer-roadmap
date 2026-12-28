# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo","numpy","matplotlib","pandas","scikit-learn"]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.datasets import load_digits
    from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
    from sklearn.metrics.pairwise import pairwise_distances_argmin
    from sklearn.model_selection import train_test_split
    from sklearn.svm import SVC
    return (SVC, accuracy_score, confusion_matrix, f1_score, load_digits, mo, np, pairwise_distances_argmin, pd, plt, train_test_split)


@app.cell
def _(mo):
    mo.md(r"""
    # Which digits trip up the classifier?

    Both models see the same 360 test images. Look for a digit the simpler model gets right and the more accurate one misses. You can run this on a CPU.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Split the data once

    Each row holds 64 pixel values. We keep roughly the same mix of digits in the training and test sets. Both models use this split.
    """)
    return


@app.cell
def _(load_digits, train_test_split):
    seed = 127
    x, y = load_digits(return_X_y=True)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, stratify=y, random_state=seed
    )
    (len(y_train), len(y_test))
    return (x_test, x_train, y_test, y_train)


@app.cell
def _(mo):
    mo.md(r"""
    ## Two ways to recognize a digit

    Average the training images for each digit, one pixel at a time. That gives us ten reference images. Our first model picks the closest one. We'll compare it with a support vector machine (SVM).
    """)
    return


@app.cell
def _(SVC, np, pairwise_distances_argmin, x_test, x_train, y_train):
    centers = np.array([x_train[y_train == digit].mean(axis=0) for digit in range(10)])
    baseline = pairwise_distances_argmin(x_test, centers)

    svm = SVC(C=5).fit(x_train, y_train)
    predictions = {"Nearest centroid": baseline, "SVM": svm.predict(x_test)}
    return (baseline, centers, predictions)


@app.cell
def _(centers, plt):
    gallery, _axes = plt.subplots(2, 5, figsize=(7, 3))
    for _digit, _ax in enumerate(_axes.flat):
        _ax.imshow(centers[_digit].reshape(8, 8), cmap="gray", vmin=0, vmax=16)
        _ax.set_title(str(_digit))
        _ax.axis("off")

    gallery.tight_layout()
    gallery
    return


@app.cell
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


@app.cell
def _(mo):
    mo.md(r"""
    ## Which errors keep coming up?

    Read each row as the true digit and each column as a prediction. We've hidden the diagonal so the correct answers don't drown out rare mistakes. The next plot shows up to six misclassified images.
    """)
    return


@app.cell
def _(mo, predictions):
    model = mo.ui.radio(list(predictions), value="SVM", label="Model", inline=True)
    model
    return (model,)


@app.cell
def _(model, predictions):
    pred = predictions[model.value]
    return (pred,)


@app.cell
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


@app.cell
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


@app.cell
def _(mo):
    mo.md(r"""
    ## Where did the SVM do worse?

    These are the images the nearest-centroid method got right and the SVM missed. The index is the position in the test set.
    """)
    return


@app.cell
def _(baseline, pd, predictions, y_test):
    comparison = pd.DataFrame({
        "Label": y_test, "Centroid": baseline, "SVM": predictions["SVM"]
    })
    regressions = comparison[(baseline == y_test) & (predictions["SVM"] != y_test)]
    regressions.rename_axis("Test index").reset_index()
    return


@app.cell
def _(mo):
    mo.md(r"""
    Try `plt.imshow(x_test[40].reshape(8, 8), cmap='gray')` in a new cell. Cover the labels first. What digit would you have guessed?

    To try a different value of `C`, set aside some training examples for validation. If the test errors influence your choices, save a fresh set of images for the final comparison.

    **[Return to the exercise in chapter 2](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/en/02_math.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
