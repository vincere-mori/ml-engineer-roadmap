# 3. What the store knew on Monday

Chapter 3 of 11 / [Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/03_data.md)

> **Exercise**
>
> [Count purchases without using future data](#which-orders-count)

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

query = '''
SELECT customer, 180 - MAX(day) AS recency, COUNT(*) AS purchases
FROM orders
WHERE day >= 90 AND day < 180 AND received < 180
GROUP BY customer
'''
print(db.execute(query).fetchall())
```

The result `[(12, 2, 2)]` gives the customer ID, days since the last purchase and number of purchases. Remove `AND received < 180` and run the cell again. If you see `[(12, 1, 3)]`, you've let future information into the model.

Restore the condition and change the last arrival day to 181. The features for day 180 should stay the same. That's a useful regression test.

## What about customers who bought nothing?

They don't appear in the query result. If they need a score too, start from the customer table and use a `LEFT JOIN`. Before filling missing counts with zero, check whether yesterday's file actually arrived.

<details>
<summary><strong>Repeat the exercise with pandas or a bigger dataset</strong></summary>
<p></p>

Use [merge and groupby](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html) and compare the result with SQL. Try `validate="many_to_one"` when joining orders to a customer lookup. Add a duplicate customer to the lookup and see what fails.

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

<details>
<summary><strong>Code review. Can you reproduce Monday's report on Friday?</strong></summary>
<p></p>

Save a snapshot for the start of day 130. Add an order placed on day 129 but received on day 131. Rebuild snapshots for days 130 and 132.

Run the same test against SQL and [features](../../lab/churn.py). The first snapshot must stay unchanged. The second includes a three-day-old purchase. If it's one day old, you've measured age from ingestion.

For training on day 90, the last possible purchase in the label window is on day 119. Allow two days for reporting. All labels are available at the start of day 122.

</details>

---

> [!TIP]
> **[Go to chapter 4. Comparing models](04_classical_ml.md)**

[Back](02_math.md) / [All chapters](../../README.en.md#sections)
