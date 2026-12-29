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
    # Какие цифры путает модель?

    Сможешь повторить прогнозы scikit-learn на чистом NumPy? Сначала собери образец одной цифры, потом распознай все 360 рисунков. В третьем задании найдёшь ошибку SVM, которую простой алгоритм не допустил.

    В заданиях 4-6 соберёшь список клиентов для обзвона и проверишь, стоит ли переобучать модель перед сменой.

    В molab или `marimo edit` замени `return None` своим кодом и нажми `Ctrl+Enter`. Проверка под функцией обновится сама. Подсказка и решение открываются отдельно.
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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Кому позвонит магазин

    Задания 4 и 5 можно решать в любом порядке. В шестом понадобятся обе функции.
    """)
    return


@app.cell(hide_code=True)
def _():
    def run_check(test):
        try:
            message = test()
        except (TypeError, ValueError, IndexError, KeyError, AttributeError, NameError, ZeroDivisionError, NotImplementedError) as error:
            return f"Проверь аргументы и тип результата. {type(error).__name__}: {error}"
        return message if message is not None else "Замени `return None` и запусти ячейку с функцией."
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
    ### Задание 4. Заказ пришёл дважды

    Касса повторно прислала заказ, но указала другого клиента. Как собрать вчерашний отчёт, если правка пришла сегодня?

    `orders` содержит записи `Purchase(event_id, customer, day, received)`. Поля `day` и `received` обозначают день покупки и день доставки записи. Верни словарь `{клиент: (дней с последней покупки, число заказов)}`.

    Бери покупки за 90 дней до утра `day`, включая день `day - 90`. И покупка, и запись о ней должны быть строго раньше `day`.

    Среди видимых записей считай каждый `event_id` один раз. Если для одного ID расходится клиент или день покупки, вызови `ValueError`. Два разных заказа в один день засчитываются оба.

    [Глава 3](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/03_data.md#заказ-пришёл-второй-раз)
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
            return f"На утро дня 130 видны только заказы 2 и 3. Ты получил {result}."
        if snapshot(rows, 131) != {7: (4, 1), 9: (1, 2)}:
            return "На день 131 заказ со дня 40 уже выпал из окна, а оба заказа клиента 9 видны."
        copies = [Purchase(2, 3, 7, 7), Purchase(1, 3, 7, 8), Purchase(1, 3, 7, 7)]
        if snapshot(copies, 10) != {3: (3, 2)}:
            return "У клиента 3 два разных заказа в один день. Повторился только ID 1."
        first = Purchase(8, 5, 9, 9)
        for edit in (Purchase(8, 6, 9, 10), Purchase(8, 5, 10, 10)):
            try:
                yesterday = snapshot([edit, first], 10)
            except ValueError:
                return "Правка пришла в день 10. Утром этого дня её ещё не видно."
            if yesterday != {5: (1, 1)}:
                return "На день 10 видна только первая запись по ID 8."
            try:
                snapshot([first, edit], 11)
            except ValueError:
                continue
            return "Один ID, но разные клиенты или дни покупки. Ждали ValueError."
        if snapshot([Purchase(1, 4, 8, 9)], 99) != {}:
            return "За 90 дней покупок нет. Верни пустой словарь."
        return "Верно. Повтор не увеличил счётчик, а конфликт обнаружился только после доставки правки."

    feedback_snapshot = run_check(check_snapshot)
    mo.md(feedback_snapshot)
    return (feedback_snapshot,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Сначала реши, что касса успела прислать. Иначе завтрашнее исправление может сломать вчерашний расчёт. Давность считай от дня покупки.
        """),
        "Показать решение": mo.md(r"""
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

        Теперь переставь строки в обратном порядке. Какой тест поймает ошибку, если для повторного заказа просто брать последнюю запись?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 5. Кому позвонить первым?

    Первый в списке отказался от звонков. У смены всё ещё есть время на 100 человек. Кто займёт свободное место?

    `rows` хранит для каждого ID пару `(дней с покупки, число заказов)`. Исключи клиентов из `blocked` и верни список из `k` оставшихся ID в порядке обзвона.

    Готовая функция `bucket(row)` даёт ключ группы в словаре `risk`. Для незнакомой группы возьми риск 0.5. Сначала идут клиенты с большим риском, затем те, кто дольше не покупал. При равенстве выбери меньший ID. Если `k <= 0` или людей не хватает, вызови `ValueError`.

    [Глава 4](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/04_classical_ml.md#список-с-отказами-от-звонков)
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
            return f"Клиенты 7 и 9 отказались. Нужны три номера в порядке [3, 5, 2]. У тебя {result}."
        for data in (rows, dict(reversed(list(rows.items())))):
            if shortlist(data, risk, set(), 3) != [7, 9, 3]:
                return "Сверь ключ сортировки. У 7 выше риск, у 9 больше давность, а при равенстве 3 идёт перед 5."
        if shortlist(rows, {(True, 1): 0.3}, set(), 2) != [9, 3]:
            return "Риск известен только для одной группы. Для остальных возьми 0.5."
        for k in (-1, 0, 4):
            try:
                shortlist(rows, risk, {7, 9}, k)
            except ValueError:
                continue
            return f"После отказов осталось три клиента. При k={k} ждали ValueError."
        return "Верно. Отказы учтены, порядок строк больше не влияет на список."

    feedback_shortlist = run_check(check_shortlist)
    mo.md(feedback_shortlist)
    return (feedback_shortlist,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        Проверь, в какой момент ты берёшь первые `k` строк. Для сортировки по убыванию двух чисел и возрастанию третьего удобно вернуть тройку из функции `key`.
        """),
        "Показать решение": mo.md(r"""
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

        Убери ID из ключа и переверни входной словарь. Какие два клиента поменяются местами?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Задание 6. Стоит ли переобучать модель перед сменой?

    Магазин может обзвонить 100 человек в день. Сравни списки модели и простого правила на днях 130 и 180. Заказы приходят с задержкой до двух дней.

    Понадобятся твои `snapshot` и `shortlist`. Функция `churned(orders, cutoff, customers)` возвращает ID тех, кто за 30 дней со дня `cutoff` ничего не купил. Передай ей словарь со срезом в `customers`.

    1. Найди последний доступный срез для обучения. Нужны 90 дней истории, 30 дней для разметки и два дня на доставку. При `day < 122` или `as_of < day + 32` вызови `ValueError`.
    2. Обучи `fit(срез, ушедшие)` на этом срезе. Для разметки бери только записи, полученные до `day`. На утро `day` выбери `k` клиентов через `shortlist` без исключений. Для сравнения выбери ещё `k` по убыванию давности, затем по возрастанию ID.
    3. По записям, пришедшим до `as_of`, посчитай ушедших за следующие 30 дней после начала смены. Верни три числа `(попадания правила, попадания модели, сколько клиентов только в списке модели)`.

    Для своего эксперимента попробуй `backtest(make_orders(), 130, 100, 212)`.

    [Глава 7](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/07_mlops.md#что-даст-переобучение-перед-сменой)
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
            return "Сначала допиши snapshot и shortlist в заданиях 4 и 5."
        result = backtest(small, 130, 1, 162)
        if result is None:
            return None
        if result != (1, 1, 0):
            return "Оба списка должны содержать клиента 1. Проверь, что третье число считает только новых людей в списке модели."
        small.append(Purchase(3, 1, 159, 161))
        if backtest(small, 130, 1, 162) != (0, 0, 0):
            return "Клиент 1 вернулся на 159-й день. Это меняет оценку, но список на день 130 уже составлен."
        orders = make_orders()
        for day, as_of in [(121, 212), (180, 211)]:
            try:
                backtest(orders, day, 100, as_of)
            except ValueError:
                continue
            return f"При day={day} и as_of={as_of} данных ещё мало. Ждали ValueError."
        for day, k, as_of, expected in [
            (122, 50, 154, (33, 34, 4)), (130, 100, 162, (64, 69, 39)),
            (180, 100, 212, (70, 56, 59)), (151, 50, 212, (30, 32, 2)),
        ]:
            data = orders[::-1] if day == 151 else orders
            actual = backtest(data, day, k, as_of)
            if actual != expected:
                return f"День {day}, k={k}, as_of={as_of}. Ждали {expected}, получили {actual}. Проверь дату обучения и порядок при равных баллах."
        return "Верно. В день 130 модель нашла на 5 ушедших клиентов больше, в день 180 на 14 меньше. Что выберешь для следующей смены?"

    feedback_backtest = run_check(check_backtest)
    mo.md(feedback_backtest)
    return (feedback_backtest,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Подсказка": mo.md(r"""
        На день 130 последний доступный срез для обучения приходится на день 98. Восстанови признаки на утро 98-го дня. Заказы, пришедшие позже, могут участвовать в разметке, но в признаки уже не попадут.
        """),
        "Показать решение": mo.md(r"""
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

        На день 180 модель уступила правилу 14 попаданий. Попробуй зафиксировать дату обучения и оставить тот же порядок сортировки. Как изменится результат?
        """),
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **[Сравнить списки клиентов в разборе магазина](https://github.com/vincere-mori/ml-engineer-roadmap/blob/main/docs/ru/review.md)**
    """)
    return


if __name__ == "__main__":
    app.run()
