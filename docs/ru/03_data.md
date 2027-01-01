# 3. Данные на дату прогноза

[Оглавление](../../README.md#разделы) / [FAQ](notebooks.md) / [English](../en/03_data.md)

> **Задание** / [Отобрать покупки на дату прогноза](#как-собрать-признаки-на-конкретную-дату)

Утром магазин готовит список для обзвона. По каждому клиенту нужны два числа за последние 90 дней. Сколько раз он покупал и сколько дней прошло с последнего заказа? Сначала посчитай вручную, потом проверь себя в SQL и pandas.

Для практики есть [SQLBolt](https://sqlbolt.com/). После `SELECT` и `GROUP BY` попробуй соединить две таблицы. В pandas те же операции можно проделать через [`merge` и `groupby`](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html). Чуть позже понадобятся оконные функции `LAG` и `ROW_NUMBER`.

## Две даты у одной покупки

Допустим, заказ сделали в воскресенье, а в базу он попал во вторник. На момент прогноза в понедельник магазин ещё ничего о нём не знал.

В выгрузке за весь месяц этот заказ уже есть. Если отобрать покупки только по дате заказа, он попадёт в признаки за понедельник. Такая утечка данных легко переживёт проверку на пропуски и дубли.

## Как собрать признаки на конкретную дату

Признак здесь означает число, которое можно посчитать к началу дня для конкретного клиента. В [примере](../../lab/churn.py) таких чисел два. Одно показывает, как давно клиент покупал, другое показывает, как часто. У покупки есть день события `day` и день поступления `received`. Посмотрим, что попадает в прогноз на день 180.

В историю входят 90 дней перед прогнозом. Заказ должен быть сделан не раньше дня 90, а запись о нём должна прийти до начала дня 180. На бумаге или в блокноте выпиши подходящие строки для одного клиента.

| День покупки | День поступления |
| ---: | ---: |
| 89 | 90 |
| 90 | 91 |
| 178 | 179 |
| 179 | 180 |

Сколько покупок можно учесть? Сколько дней прошло с последней из них?

<details>
<summary><strong>Сверить отбор и расчёт</strong></summary>
<p></p>

![Для прогноза на день 180 подходят заказы за дни 90 и 178.](../../assets/cutoff.svg)

| Покупка | Поступила | Учитываем | Причина |
| ---: | ---: | --- | --- |
| 89 | 90 | Нет | Вне окна последних 90 дней |
| 90 | 91 | Да | Левая граница включена |
| 178 | 179 | Да | Известна к началу дня |
| 179 | 180 | Нет | На момент расчёта ещё не видна |

Если это заказы одного клиента, у него две известные покупки. С последней прошло два дня. О покупке за 179-й день магазин ещё не знал. Заказ из 89-го дня уже не входит в расчёт.

</details>

## Перенеси логику в SQL

Вставь этот код в новую ячейку [Colab](https://colab.research.google.com/) или запусти как Python-скрипт. SQLite входит в стандартную библиотеку. Таблица из четырёх строк создаётся прямо в памяти.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (customer INTEGER, day INTEGER, received INTEGER)")
orders = [(12, 89, 90), (12, 90, 91), (12, 178, 179), (12, 179, 180)]
db.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders)
```

Напиши запрос в переменной `query`. Для каждого клиента выведи его номер, число дней с последней покупки и количество покупок. Список готовят утром 180-го дня по истории за предыдущие 90 дней. Учти, когда магазин узнал о каждом заказе.

После запроса выведи результат.

```python
print(db.execute(query).fetchall())
```

Проверь себя ещё на одной строке. В той же базе добавь покупку клиента 13 с датами `(179, 181)`. Должен ли он попасть в результат?

```python
db.execute("INSERT INTO orders VALUES (13, 179, 181)")
print(db.execute(query).fetchall())
```

<details>
<summary><strong>Подсказка</strong></summary>
<p></p>

Представь, что выполняешь запрос утром 180-го дня. Дату последнего заказа надо искать среди тех строк, которые ты уже мог увидеть. Для первой даты окна и дня прогноза границы разные.

</details>

<details>
<summary><strong>Сверить строки без SQL</strong></summary>
<p></p>

До и после вставки должен остаться один результат `[(12, 2, 2)]`. Обе двойки верны, но означают разное. Последней покупке два дня, всего их две. О заказе клиента 13 магазин узнает только завтра.

</details>

<details>
<summary><strong>Посмотреть запрос и найти утечку</strong></summary>
<p></p>

```python
query = '''
SELECT customer, 180 - MAX(day) AS recency, COUNT(*) AS purchases
FROM orders
WHERE day >= 90 AND day < 180 AND received < 180
GROUP BY customer
ORDER BY customer
'''
print(db.execute(query).fetchall())
```

Убери `AND received < 180` и повтори запрос. Теперь у клиента 12 получится `(12, 1, 3)`. Если успел добавить строку для клиента 13, в результате появится и он. В обоих случаях расчёт «знает» о заказах, которые ещё не пришли.

</details>

<details>
<summary><strong>Проверить SQL через pandas</strong></summary>
<p></p>

Если убирал условие `received < 180`, верни его в `query`. Продолжай в той же сессии с открытой базой `db`. Локально установи pandas командой `python -m pip install pandas`.

Допиши `pandas_snapshot` без SQL. Верни список троек `(customer, recency, purchases)` по возрастанию номера клиента. Код должен работать и завтра, когда `today` изменится.

```python
import pandas as pd

orders_df = pd.read_sql_query("SELECT * FROM orders", db)

def pandas_snapshot(frame, today):
    return None
```

У клиента 12 оба числа равны двум. Если перепутать столбцы, этого даже не заметишь. Проверь функцию ещё на двух клиентах. Должно получиться три `True`.

```python
sample = pd.DataFrame(
    [(14, 151, 152), (14, 165, 178), (14, 170, 180), (15, 89, 90)],
    columns=orders_df.columns,
)
print(pandas_snapshot(sample, 180) == [(14, 15, 2)])
print(pandas_snapshot(sample, 181) == [(14, 11, 3)])
print(pandas_snapshot(orders_df, 180) == sorted(db.execute(query).fetchall()))
```

<details>
<summary><strong>Подсказка</strong></summary>
<p></p>

Сначала реши, какие строки можно видеть этим утром. Только потом группируй их. Какая покупка впервые появится утром 181-го дня?

</details>

<details>
<summary><strong>Сверить код и даты</strong></summary>
<p></p>

```python
def pandas_snapshot(frame, today):
    visible = frame[
        (frame["day"] >= today - 90)
        & (frame["day"] < today)
        & (frame["received"] < today)
    ]
    rows = []
    for customer, group in visible.groupby("customer", sort=True):
        rows.append((customer, today - group["day"].max(), len(group)))
    return rows
```

На день 180 последняя известная покупка клиента 14 была в день 165. На следующее утро станет видна покупка за день 170. Поэтому давность уменьшилась, хотя с вечера новых заказов не было.

</details>

</details>

Клиенты без покупок в этом окне не попадут в результат. Если списку нужны и они, начни с таблицы клиентов и присоедини агрегаты через `LEFT JOIN`. Заранее реши, чем отсутствие покупок отличается от сбоя загрузки.

<details>
<summary><strong>Когда пригодятся pandas, DuckDB и Spark</strong></summary>
<p></p>

Первые расчёты удобно сверять в pandas и SQL. В pandas укажи `validate="many_to_one"` при соединении со справочником, если ожидаешь единственную запись на ключ. Для истории в Parquet попробуй DuckDB. До перехода на Spark измерь объём чтения, время соединения и пиковую память.

Разбери [оконные функции](https://www.postgresql.org/docs/current/tutorial-window.html), чтобы найти предыдущий заказ, и [пример Feast](https://docs.feast.dev/getting-started/concepts/point-in-time-joins), чтобы восстановить признаки на разные даты. Отдельно потренироваться можно на [SQL-EX](https://sql-ex.ru/).

</details>

## Расчёт на данных магазина

<details>
<summary><strong>Запустить расчёт из главы 4 на компьютере</strong></summary>
<p></p>

Это полный пример с 2000 покупателями из следующей главы. Хватит Git и Python 3.10+. Если проект уже скачан, выполни только последние две команды из его корня.

```bash
git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
cd ml-engineer-roadmap
python lab/churn.py
python -m unittest discover -s lab
```

В [тестах](../../lab/test_churn.py) посмотри, какие покупки исключаются при расчёте признаков.

</details>

## Заказ пришёл второй раз

Касса повторно прислала вчерашний заказ. Номер тот же, покупатель другой. Что должно произойти при пересчёте вчерашнего отчёта? А при сборке сегодняшнего?

**[Решить в Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.ipynb#scrollTo=snapshot-task)** / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits.py/wasm) / задание 4 `snapshot`

<details>
<summary><strong>Написать <code>snapshot</code> и пройти тесты</strong></summary>
<p></p>

Допиши `snapshot(orders, day)`. Входные строки имеют вид `Purchase(event_id, customer, day, received)`. Верни словарь `{клиент: (дней с последней покупки, число заказов)}`.

Оставь покупки за 90 дней до среза, включая левую границу. Сам день среза исключи. Запись должна прийти строго до среза. Среди оставшихся строк один `event_id` считается один раз. Если по нему расходятся покупатель или день покупки, вызови `ValueError`. Два заказа с разными ID в один день считаются отдельно.

Для [локального запуска](notebooks.md#задания-с-тестами) пиши код в [lab/practice.py](../../lab/practice.py). Проверка из корня проекта

```bash
python lab/check_practice.py Snapshot
```

<details>
<summary><strong>Подсказка</strong></summary>
<p></p>

Сначала реши, что касса успела прислать. Иначе завтрашнее исправление может сломать вчерашний расчёт. Давность считай от дня покупки.

</details>

<details>
<summary><strong>Сверить код и разобрать результат</strong></summary>
<p></p>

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

</details>

</details>

<details>
<summary><strong>На ревью</strong> / Как воспроизвести понедельник в пятницу?</summary>
<p></p>

Сохрани срез на начало дня 130. Добавь заказ дня 129, полученный в день 131. Повтори расчёт за день 130 и за день 132.

Сделай один тест для SQL и для [features](../../lab/churn.py). В первом срезе ничего не меняется. Во втором заказ уже виден, его возраст равен трём дням. Если возраст получился один день, ты посчитал его от даты загрузки.

Для обучения на дне 90 последняя покупка в окне ответа приходится на день 119. При задержке до двух дней только к началу дня 122 известны все метки.

</details>

---

**[Глава 4. Как сравнивать модели](04_classical_ml.md)**

[Назад](02_math.md) / [Все главы](../../README.md#разделы)
