# 1. Python and your first tests

[Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/01_foundations.md)

> **Exercise** / [Count each order once](#duplicate-orders)

If `order["amount"]` looks unfamiliar, try the free book [Think Python](https://allendowney.github.io/ThinkPython/).

## Duplicate orders

The export shows three payments of 500. Accounting says some rows came in twice. How much did the store sell?

```python
orders = [
    {"event_id": 7, "amount": 500},
    {"event_id": 7, "amount": 500},
    {"event_id": 8, "amount": 500},
]
```

Write `unique_orders(orders)`. Return a list in the order you first saw each purchase. Skip exact duplicates even if other rows come between them. If two rows share an `event_id` but disagree on any field, raise `ValueError`.

Use [Colab](https://colab.research.google.com/) or save the code as `orders.py`. Put the code below after your function and the sample data.

```python
total = 0
for order in unique_orders(orders):
    total += order["amount"]
print(total)
```

<details>
<summary><strong>Hint</strong></summary>
<p></p>

Compare the first row with the second and then with the third. Which field distinguishes purchases? What would you need to keep to spot two different amounts for the same purchase?

</details>

<a name="unittest"></a>

<details>
<summary><strong>Run three tests on your function</strong></summary>
<p></p>

Run this below your function. It checks a nonconsecutive duplicate, conflicting amounts and an empty list.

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

Look for `OK`. Then try the same ID and amount with a different customer. Which [unittest](https://docs.python.org/3/library/unittest.html) case could you adapt?

</details>

<details>
<summary><strong>Check the total and compare implementations</strong></summary>
<p></p>

![Order 7 appears twice. Order 8 has the same amount and a different ID. Revenue is 1,000.](../../assets/duplicates.en.svg)

The total is **1,000**. Order 7 appears twice. Order 8 counts separately even though the amount matches.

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

Keeping the whole row lets us catch a conflicting amount. A set of IDs alone would miss it. Replacing an existing dictionary entry keeps its original position.

</details>

<details>
<summary><strong>What changes when the file gets too big?</strong></summary>
<p></p>

Read the orders a line at a time. That cuts the memory used by the input list, but `seen` still grows with every distinct order. Try timing a list lookup and a dictionary lookup on 1,000 rows, then on 100,000. If the same orders arrive every day, consider enforcing unique IDs in the database.

For your next experiment, keep the code in [Git](https://git-scm.com/book/en/v2) and give the project its own [Python environment](https://docs.python.org/3/library/venv.html). Run `git diff` before training. It's an easy way to spot an accidental change to the test split.

</details>

<details>
<summary><strong>Code review</strong> / An order arrives twice. When is it safe to skip it?</summary>
<p></p>

Put one copy of order 7 at the end of a file and another at the start of the next one. A fresh `seen` dictionary for each file will double-count that order.

Import both batches into SQLite with `event_id` as the primary key. Skip exact repeats and flag conflicting amounts. Stop after committing the first batch, then replay both files.

You should have two rows and 1,000 in sales. Change the second copy of order 7 to 600. Report a conflict and keep the original 500. Why would `INSERT OR IGNORE` alone miss the problem?

</details>

---

**[Chapter 2. The math behind a prediction](02_math.md)**

[All chapters](../../README.en.md#sections)
