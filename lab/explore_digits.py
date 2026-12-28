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
    # Какие цифры путает модель?

    На одних и тех же 360 рисунках сравним два способа распознать цифру. Найдём ошибки, которые появились только у более точной модели. Для примера хватит CPU.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Одинаковый тест

    В каждой строке 64 яркости пикселей. Разделим изображения один раз и сохраним доли классов. Тест оставим для итогового сравнения.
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
    ## Два прогноза

    Для каждой цифры усредним яркости пикселей на обучающих рисунках. Получится десять образцов. Первый алгоритм выбирает ближайший к рисунку образец. С ним сравним метод опорных векторов (SVM).
    """)
    return


@app.cell
def _(SVC, np, pairwise_distances_argmin, x_test, x_train, y_train):
    centers = np.array([x_train[y_train == digit].mean(axis=0) for digit in range(10)])
    baseline = pairwise_distances_argmin(x_test, centers)

    svm = SVC(C=5).fit(x_train, y_train)
    predictions = {"Ближайший центр": baseline, "SVM": svm.predict(x_test)}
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
            "Модель": name,
            "Верно": (pred == y_test).sum(),
            "Ошибок": (pred != y_test).sum(),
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
    ## Какие ошибки повторяются?

    По строкам идут настоящие цифры, по столбцам прогнозы. Диагональ обнулена, чтобы правильные ответы не скрывали редкие ошибки. Ниже показаны первые шесть промахов или все, если их меньше.
    """)
    return


@app.cell
def _(mo, predictions):
    model = mo.ui.radio(list(predictions), value="SVM", label="Модель", inline=True)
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

    _ax.set(xticks=range(10), yticks=range(10), xlabel="Прогноз", ylabel="Метка")
    _ax.set_title("Ошибки по классам")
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
        _ax.set_title(f"Метка {y_test[_idx]}, прогноз {pred[_idx]}")

    examples.tight_layout()
    examples
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Где стало хуже?

    В таблице остались рисунки, которые первый метод распознал верно, а SVM перепутала. Индекс соответствует позиции в тестовой выборке.
    """)
    return


@app.cell
def _(baseline, pd, predictions, y_test):
    comparison = pd.DataFrame({
        "Метка": y_test, "Центр": baseline, "SVM": predictions["SVM"]
    })
    regressions = comparison[(baseline == y_test) & (predictions["SVM"] != y_test)]
    regressions.rename_axis("Индекс в тесте").reset_index()
    return


@app.cell
def _(mo):
    mo.md(r"""
    Выбери один индекс из таблицы и выведи рисунок через `plt.imshow(x_test[индекс].reshape(8, 8))`. Попробуй назвать цифру, закрыв подписи.

    В следующем эксперименте выдели валидацию из обучающей части и подбирай параметр `C` только на ней. Для честной оценки после изучения этих ошибок пригодятся новые изображения.

    **[Вернуться к математике в главе 2](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/02_math.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
