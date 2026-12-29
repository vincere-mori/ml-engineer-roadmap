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
    # Какие цифры путает модель?

    Сможешь повторить прогнозы scikit-learn на чистом NumPy? Сначала собери образец одной цифры, потом распознай все 360 рисунков. В конце найдёшь ошибку SVM, которую простой алгоритм не допустил.

    В режиме `marimo edit` замени `return None` своим кодом в каждом из трёх заданий. Запусти ячейку с функцией, и проверка под ней обновится сама. Можно открыть подсказку, не заглядывая в решение.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Одинаковый тест

    В каждой строке 64 яркости пикселей. Разделим изображения один раз и сохраним доли классов. Тест оставим для итогового сравнения.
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
    ## Два прогноза

    Одна строка в `x_train` хранит рисунок, а в `y_train` на той же позиции стоит цифра. Посмотри на средние рисунки из `NearestCentroid`. Они послужат образцом для проверки твоего кода.
    """)
    return


@app.cell(hide_code=True)
def _(NearestCentroid, np, x_train, y_train):
    # пропускаем пиксели, которые на всех обучающих рисунках чёрные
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
    ### Задание 1. Средняя восьмёрка

    Напиши `mean_digit`. На входе матрица рисунков `images`, массив меток `labels` и нужная цифра `digit`. Верни одномерный массив средних яркостей, по одному числу на пиксель. Для восьмёрки получится 64 числа. В `images` могут быть и рисунки поменьше.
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
            return 'Замени `return None` и запусти ячейку с функцией.'
        if np.shape(result) != (3,):
            return "У маленьких рисунков три пикселя. Нужна форма (3,). Проверь ось усреднения."
        if not np.allclose(result, [1.5, 4, 5]):
            return "Для двух восьмёрок ждали [1.5, 4, 5]. Вторая строка относится к единице."
        for digit in range(10):
            image = mean_digit(x_train, y_train, digit)
            if np.shape(image) != (64,) or not np.allclose(image, centers[digit]):
                return f"Образец для цифры {digit} отличается от того, что в галерее."
        return "Верно. Все десять образцов совпали с галереей."

    try:
        feedback_mean_digit = check_mean_digit()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_mean_digit = f"Проверь аргументы и тип результата. {type(_err).__name__}: {_err}"

    mo.md(feedback_mean_digit)
    return (feedback_mean_digit,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Начни с `labels == digit`. Какие строки останутся, если передать эту маску в `images[...]`? Теперь подумай, по какой оси усреднять, чтобы сохранить все столбцы.
        """),
        "Показать решение": mo.md(r"""
        ```python
        def mean_digit(images, labels, digit):
            return images[labels == digit].mean(axis=0)
        ```

        У каждого пикселя свой столбец. При `axis=0` все выбранные строки дают один средний рисунок.
        """),
    })
    return


@app.cell(hide_code=True)
def _(SVC, active, reference, x_test, x_train, y_train):
    baseline = reference.predict(x_test[:, active])
    svm = SVC(C=5).fit(x_train, y_train)
    predictions = {"Ближайший центр": baseline, "SVM": svm.predict(x_test)}
    return (baseline, predictions,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 2. Какой образец ближе?

    Для каждого рисунка выбери ближайший образец по евклидову расстоянию. В `templates` строки идут в порядке цифр от 0 до 9. Верни по одному индексу строки на рисунок. Если расстояния равны, бери первый индекс. В маленьком тесте образцов всего три.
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
            return 'Замени `return None` и запусти ячейку с функцией.'
        if not np.array_equal(result, [2, 0, 1]):
            return "Ждали [2, 0, 1]. Точка [1, 0] ровно посередине. Выбери первый из двух образцов."
        predicted = np.asarray(predict_digits(x_test, centers))
        if predicted.shape != baseline.shape:
            return "На 360 рисунков нужен одномерный массив из 360 прогнозов."
        misses = np.flatnonzero(predicted != baseline)
        if len(misses):
            return f"Сравни расстояния для x_test[{misses[0]}]. Здесь прогноз отличается от scikit-learn."
        return "Верно. Все 360 прогнозов совпали со scikit-learn. Сколько из них совпало с разметкой?"

    try:
        feedback_predict_digits = check_predict_digits()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_predict_digits = f"Проверь аргументы и тип результата. {type(_err).__name__}: {_err}"

    mo.md(feedback_predict_digits)
    return (feedback_predict_digits,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Возьми один рисунок. `templates - image` даёт разности по всем пикселям сразу. Сведи каждую строку к одному расстоянию. Чем отличаются `min` и `argmin`?
        """),
        "Показать решение": mo.md(r"""
        ```python
        def predict_digits(images, templates):
            predictions = []
            for image in images:
                distances = np.linalg.norm(templates - image, axis=1)
                predictions.append(np.argmin(distances))
            return np.array(predictions)
        ```

        `axis=1` объединяет пиксели одного образца. `argmin` возвращает номер ближайшего образца и при равенстве выбирает первый.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Теперь сравни ближайший центр и метод опорных векторов (SVM) на одних и тех же рисунках.
    """)
    return


@app.cell(hide_code=True)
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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Какие ошибки повторяются?

    По строкам идут настоящие цифры, по столбцам прогнозы. Диагональ обнулена, чтобы правильные ответы не скрывали редкие ошибки. Ниже показаны первые шесть промахов или все, если их меньше.
    """)
    return


@app.cell(hide_code=True)
def _(mo, predictions):
    model = mo.ui.radio(list(predictions), value="SVM", label="Модель", inline=True)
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

    _ax.set(xticks=range(10), yticks=range(10), xlabel="Прогноз", ylabel="Метка")
    _ax.set_title("Ошибки по классам")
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
        _ax.set_title(f"Метка {y_test[_idx]}, прогноз {pred[_idx]}")

    examples.tight_layout()
    examples
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 3. Где SVM ошиблась?

    Верни индексы рисунков, где первая модель `old` угадала цифру из `labels`, а вторая `new` ошиблась. Сохрани порядок тестовой выборки. Если таких случаев нет, верни пустой список или массив.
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
            return 'Замени `return None` и запусти ячейку с функцией.'
        if not np.array_equal(result, [0, 4]):
            return "Ждали индексы [0, 4]. На позиции 1 стало лучше, на позиции 2 обе модели ошиблись."
        if not np.array_equal(regression_indices(labels, old, old), []):
            return "У одинаковых прогнозов список должен быть пустым."
        indices = np.asarray(regression_indices(y_test, baseline, predictions["SVM"]))
        if indices.dtype.kind not in "iu" or indices.shape != (1,) or not 0 <= indices[0] < len(y_test):
            return "Ждали один индекс из тестовой выборки."
        i = int(indices[0])
        if baseline[i] != y_test[i] or predictions["SVM"][i] == y_test[i]:
            return "На полном тесте проверь порядок моделей и индексы до фильтрации."
        return f"Верно. Индекс {i}. Метка {y_test[i]}, ближайший центр {baseline[i]}, SVM {predictions['SVM'][i]}."

    try:
        feedback_regression_indices = check_regression_indices()
    except (TypeError, ValueError, IndexError, KeyError, AttributeError) as _err:
        feedback_regression_indices = f"Проверь аргументы и тип результата. {type(_err).__name__}: {_err}"

    mo.md(feedback_regression_indices)
    return (feedback_regression_indices,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Модели разошлись. Достаточно ли этого? Сравни каждую с правильными метками. Объедини два условия через `&` и найди позиции `True`.
        """),
        "Показать решение": mo.md(r"""
        ```python
        def regression_indices(labels, old, new):
            lost = (old == labels) & (new != labels)
            return np.flatnonzero(lost)
        ```

        Скобки нужны из-за приоритета `&`. Если обе модели ошиблись, первое условие ложно.
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Попробуй разглядеть ошибку сам. Подставь найденный индекс вместо `i` в новой ячейке и запусти `plt.imshow(x_test[i].reshape(8, 8), cmap="gray")`. Какие штрихи могли сбить SVM с толку?

    В следующем эксперименте выдели валидацию из обучающей части и подбирай параметр `C` только на ней. Для честной оценки после изучения этих ошибок пригодятся новые изображения.

    **[Вернуться к математике в главе 2](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/02_math.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
