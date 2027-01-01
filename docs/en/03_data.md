# 3. What the store knew on Monday

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/03_data.md)

> **Exercise** / [Count purchases without using future data](#which-orders-count)

A purchase happens on Sunday. The warehouse receives the record on Tuesday. An export you pull today will show the sale on Sunday. A model that ran on Monday had no way to know about it.

That small difference between event time and arrival time is enough to make a test score look better than the model could ever do in use.

## Which orders count?

The store prepares its call list at the start of day 180. It uses purchases from the previous 90 days. For this exercise a row stamped as received on day 180 arrives **after** the list is ready.

| Purchase day | Received on |
| ---: | ---: |
| 89 | 90 |
| 90 | 91 |
| 178 | 179 |
| 179 | 180 |

All four rows belong to one customer. Count the purchases the store can use. How many days have passed since the most recent one?

<details>
<summary><strong>Check your answer</strong></summary>
<p></p>

![Only the orders from days 90 and 178 qualify for the day 180 forecast.](../../assets/cutoff.en.svg)

Keep days 90 and 178. Day 89 is too old and the record for day 179 arrived too late. The two features for this customer are a purchase count of 2 and a recency of 2 days.

</details>

## Try the filter in SQL

If you're new to SQL, practice `SELECT`, `WHERE` and `GROUP BY` in [SQLBolt](https://sqlbolt.com/). Then paste this example into [Colab](https://colab.research.google.com/) or a Python script. SQLite comes with Python and the table lives in memory.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (customer INTEGER, day INTEGER, received INTEGER)")
orders = [(12, 89, 90), (12, 90, 91), (12, 178, 179), (12, 179, 180)]
db.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders)
```

Write a query in a Python string called `query`. Return each customer’s ID, days since their last purchase and purchase count. The list goes out at the start of day 180 and covers the previous 90 days. Account for when the store learned about each purchase.

Run your query.

```python
print(db.execute(query).fetchall())
```

Try one more row in the same database. Customer 13 bought on day 179 and the record arrived on day 181. Should this customer appear?

```python
db.execute("INSERT INTO orders VALUES (13, 179, 181)")
print(db.execute(query).fetchall())
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Picture running this on the morning of day 180. Which rows could you have seen by then? Decide which end of the 90-day window is inclusive before finding the latest purchase.

</details>

<details>
<summary><strong>Check the rows without seeing SQL</strong></summary>
<p></p>

Both runs should return `[(12, 2, 2)]`. The last purchase was two days ago and there were two purchases. The store won’t see customer 13’s order until tomorrow.

</details>

<details>
<summary><strong>Compare queries and spot the leak</strong></summary>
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

Remove `AND received < 180` and run the query again. Customer 12 now has `(12, 1, 3)`. If you added customer 13, that row appears too. Both changes use information the store didn’t have yet.

</details>

<details>
<summary><strong>Check the SQL result with pandas</strong></summary>
<p></p>

Restore `received < 180` in `query` if you removed it. Keep the same session with `db` open. If you’re running locally, install pandas with `python -m pip install pandas`.

Fill in `pandas_snapshot` without using SQL. Return a list of `(customer, recency, purchases)` tuples sorted by customer ID. It should still work tomorrow when `today` changes.

```python
import pandas as pd

orders_df = pd.read_sql_query("SELECT * FROM orders", db)

def pandas_snapshot(frame, today):
    return None
```

Both numbers for customer 12 are two. Swapping the columns would go unnoticed. Try two more customers. You should get three `True` values.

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
<summary><strong>Hint</strong></summary>
<p></p>

Filter for what was visible that morning before grouping. Which purchase first appears on the morning of day 181?

</details>

<details>
<summary><strong>Check the code and dates</strong></summary>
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

On day 180, the last known purchase for customer 14 was on day 165. The next morning the purchase from day 170 becomes visible. Recency falls even though nobody placed a new order overnight.

</details>

</details>

## What about customers who bought nothing?

They don't appear in the query result. If they need a score too, start from the customer table and use a `LEFT JOIN`. Before filling missing counts with zero, check whether yesterday's file actually arrived.

<details>
<summary><strong>Working with larger tables</strong></summary>
<p></p>

When you [join orders to a customer lookup](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html), try `validate="many_to_one"`. Add a duplicate customer to the lookup and see what fails.

Once you need each customer's previous purchase, try [window functions](https://www.postgresql.org/docs/current/tutorial-window.html). To reconstruct features at many prediction times, see [point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins). [SQL-EX](https://sql-ex.ru/) has more practice queries.

</details>

## Run the store example

These commands use Git and Python 3.10 or later. If you already have a copy, run the last two from the repository root. The [script](../../lab/churn.py) generates purchases for 2,000 fictional customers. The [tests](../../lab/test_churn.py) cover late and duplicate records.

```bash
git clone https://github.com/vincere-mori/ml-engineer-roadmap.git
cd ml-engineer-roadmap
python lab/churn.py
python -m unittest discover -s lab
```

Keep the output for the next chapter. We'll use the two lines under `day=130` to decide which list to send.

## The same order arrived twice

The register resent an order a day later. This time it named a different customer. Should that correction break yesterday's report?

**[Solve in Colab](https://colab.research.google.com/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/digits.en.ipynb#scrollTo=snapshot-task)** / [molab](https://molab.marimo.io/github/vincere-mori/ml-engineer-roadmap/blob/main/lab/explore_digits_en.py/wasm) / exercise 4 `snapshot`

<details>
<summary><strong>Implement <code>snapshot</code> and run the tests</strong></summary>
<p></p>

Implement `snapshot(orders, day)`. Each row is a `Purchase(event_id, customer, day, received)`. Return `{customer: (days_since_last_order, order_count)}`.

Keep the previous 90 days of purchases, including the left edge and excluding the cutoff day. Only use rows received strictly before the cutoff. Within that set, count an event ID once. Raise `ValueError` if the customer or purchase day disagrees for the same ID. Two IDs on the same day are two orders.

To [work locally](notebooks.md#coding-exercises), edit [lab/practice.py](../../lab/practice.py) and run this from the project root.

```bash
python lab/check_practice.py Snapshot
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Filter for what had arrived first. A future correction must not break an earlier report. Measure age from the purchase date.

</details>

<details>
<summary><strong>Check the code and interpret the result</strong></summary>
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

Reverse the input. Which test catches a policy of always keeping the last copy of an order?

</details>

</details>

<details>
<summary><strong>Code review</strong> / Can you reproduce Monday's report on Friday?</summary>
<p></p>

Save a snapshot for the start of day 130. Add an order placed on day 129 but received on day 131. Rebuild snapshots for days 130 and 132.

Run the same test against SQL and [features](../../lab/churn.py). The first snapshot must stay unchanged. The second includes a three-day-old purchase. If it's one day old, you've measured age from ingestion.

For training on day 90, the last possible purchase in the label window is on day 119. Allow two days for reporting. All labels are available at the start of day 122.

</details>

---

**[Chapter 4. Comparing models](04_classical_ml.md)**

[Back](02_math.md) / [All chapters](../../README.en.md#sections)
