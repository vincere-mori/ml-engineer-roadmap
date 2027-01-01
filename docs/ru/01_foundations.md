# 1. Python и первые тесты

[Оглавление](../../README.md#разделы) / [FAQ](notebooks.md) / [English](../en/01_foundations.md)

> **Задание** / [Посчитать выручку без повторов](#пример-с-повторными-заказами)

Если запись `order["amount"]` пока непривычна, загляни в разделы 3 и 4 [учебника по Python](https://education.yandex.ru/handbook/python).

## Пример с повторными заказами

В отчёте за вчера три строки по 500 рублей. Бухгалтер заметил, что часть заказов загрузили дважды. Сколько на самом деле выручил магазин?

```python
orders = [
    {"event_id": 7, "amount": 500},
    {"event_id": 7, "amount": 500},
    {"event_id": 8, "amount": 500},
]
```

Напиши `unique_orders(orders)`. Верни список покупок в порядке первого появления. Точную копию пропусти, даже если между повторами есть другие заказы. Если под одним `event_id` пришли разные данные, вызови `ValueError`.

Попробуй в [Colab](https://colab.research.google.com/) или в файле `orders.py`. После функции и списка добавь подсчёт выручки.

```python
total = 0
for order in unique_orders(orders):
    total += order["amount"]
print(total)
```

<details>
<summary><strong>Подсказка</strong></summary>
<p></p>

Сравни первую строку со второй, а потом с третьей. По какому полю видно, что покупка другая? Что придётся запомнить, чтобы заметить конфликт сумм?

</details>

<a name="unittest"></a>

<details>
<summary><strong>Проверить свой код на трёх примерах</strong></summary>
<p></p>

Вставь тесты после своей функции. Они проверят повтор через строку, конфликт суммы и пустой список.

```python
import unittest

class OrderTests(unittest.TestCase):
    def test_duplicate(self):
        a = {"event_id": 7, "user_id": 12, "amount": 500}
        b = {**a, "event_id": 8}
        self.assertEqual(unique_orders([a, b, a.copy()]), [a, b])

    def test_conflict(self):
        a = {"event_id": 7, "user_id": 12, "amount": 500}
        other = {**a, "amount": 600}
        self.assertRaises(ValueError, unique_orders, [a, other])

    def test_empty(self):
        self.assertEqual(unique_orders([]), [])

suite = unittest.defaultTestLoader.loadTestsFromTestCase(OrderTests)
unittest.TextTestRunner().run(suite)
```

Если видишь `OK`, попробуй ещё случай, где совпали номер и сумма, но сменился покупатель. Какой из трёх тестов ближе всего к нему?

</details>

<details>
<summary><strong>Сверить выручку и посмотреть решение</strong></summary>
<p></p>

![Чек заказа 7 попал в отчёт дважды. У заказа 8 та же сумма, но другой номер. Выручка 1000 рублей.](../../assets/duplicates.svg)

Выручка **1000 рублей**. Повторился заказ 7. Заказ 8 считаем отдельно, хотя сумма та же.

```python
def unique_orders(orders):
    seen = {}
    for order in orders:
        key = order["event_id"]
        if key in seen and seen[key] != order:
            raise ValueError(f"Conflicting event {key}")
        seen[key] = order
    return list(seen.values())
```

Словарь хранит первую запись целиком. Если оставить только номера, конфликт сумм пройдёт незамеченным. При повторной записи того же ключа его место в словаре сохраняется.

</details>

<details>
<summary><strong>Что пригодится в первом проекте</strong></summary>
<p></p>

- [Git](https://git-scm.com/book/ru/v2). Для начала хватит второй главы. Перед очередным экспериментом удобно посмотреть `git diff` и убедиться, что вместе с моделью ты случайно не поменял разбиение данных.
- [Виртуальное окружение](https://docs.python.org/3/library/venv.html). Заведи отдельное для проекта. Однажды захочется обновить библиотеку, а старый эксперимент ещё придётся повторить.
- [Тесты](https://docs.python.org/3/library/unittest.html). Проще всего начать с функции, для которой можно выписать ответ на бумаге.

</details>

<details>
<summary><strong>А если в файле сто тысяч строк?</strong></summary>
<p></p>

Замени словарь `seen` списком и замерь время на тысяче строк. Потом повтори на ста тысячах. Сколько записей придётся просмотреть, чтобы убедиться, что заказа в списке ещё нет?

А теперь представь, что нужно выбрать сто клиентов с самым высоким риском оттока. Пока все оценки лежат в памяти, их можно отсортировать. Если оценки приходят по одной, посмотри, как устроен `heapq.nlargest`.

[Учебник по алгоритмам](https://education.yandex.ru/handbook/algorithms) / [Введение в Linux](https://stepik.org/course/73) / [Тесты из практикума](../../lab/test_churn.py)

</details>

<details>
<summary><strong>На ревью</strong> / Файл пришёл второй раз. Когда можно пропустить строку?</summary>
<p></p>

На небольшом файле словаря хватает. Теперь один заказ лежит в конце первого файла и в начале второго. Если создать `seen` заново, выручка удвоится для этого заказа.

Сделай импорт в SQLite с первичным ключом `event_id`. Точный повтор пропускай, конфликт суммы отправляй на разбор. Прерви программу после записи первой пачки и загрузи обе пачки ещё раз.

Для двух заказов по 500 должно остаться две записи и 1000 выручки. Подмени вторую копию заказа 7 на 600. В отчёте нужен конфликт, а исходные 500 должны сохраниться. Почему одного `INSERT OR IGNORE` тут мало?

</details>

---

**[Глава 2. Математика на примерах](02_math.md)**

[Все главы](../../README.md#разделы)
