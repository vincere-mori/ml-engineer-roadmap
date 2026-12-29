# 1. Python and your first tests

Chapter 1 of 11 / [Contents](../../README.en.md#sections) / [FAQ](notebooks.md) / [Русский](../ru/01_foundations.md)

> **Exercise**
>
> [Count each order once](#duplicate-orders)

The first job is to work out how much a store sold yesterday. Someone imported the same file twice. If you add up every row, the store has had a suspiciously good day.

You'll need a loop, a dictionary and a function. If `order["amount"]` looks unfamiliar, try the free book [Think Python](https://allendowney.github.io/ThinkPython/).

## Duplicate orders

Open [Colab](https://colab.research.google.com/), create a blank notebook and paste the whole example into one cell. Press Shift+Enter. On your own machine, you can save it as `orders.py` and run `python orders.py`.

Two orders from the same customer can look identical. The store gives each purchase an `event_id`, so we can tell a repeat purchase from a repeat import.

```python
def unique_orders(orders):
    seen = {}
    for order in orders:
        key = order["event_id"]
        if key in seen and seen[key] != order:
            raise ValueError(f"Conflicting event {key}")
        seen[key] = order
    return list(seen.values())

orders = [
    {"event_id": 7, "user_id": 12, "amount": 500},
    {"event_id": 7, "user_id": 12, "amount": 500},
    {"event_id": 8, "user_id": 12, "amount": 500},
]

print(sum(row["amount"] for row in unique_orders(orders)))
```

You should get 1,000. There are three rows worth 500 each, but only two distinct orders.

1. Change the final ID from 8 to 7 and run it again.
2. Leave the ID at 7 and change just the last amount to 600. Which price should the store use?

<details>
<summary><strong>Check the two results</strong></summary>

With three identical rows, sales come to 500. Once the amounts disagree, the function raises `ValueError`. Picking the last row would silently assume that files always arrive in order. Ask how the source records corrections before making that choice.

</details>

<details>
<summary><strong>Turn the duplicate check into a test</strong></summary>

Add this cell below the function. The test passes even if you left the conflicting row in the previous cell because it supplies its own orders.

```python
import unittest

class OrderTests(unittest.TestCase):
    def test_duplicate(self):
        order = {"event_id": 7, "amount": 500}
        self.assertEqual(unique_orders([order, order]), [order])

unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(OrderTests))
```

Look for `OK`. For the conflicting case, make a copy called `other` with a different amount and try `self.assertRaises(ValueError, unique_orders, [order, other])` in a second test method. See [unittest](https://docs.python.org/3/library/unittest.html).

</details>

<details>
<summary><strong>What changes when the file gets too big?</strong></summary>

Read the orders a line at a time. That cuts the memory used by the input list, but `seen` still grows with every distinct order. Try timing a list lookup and a dictionary lookup on 1,000 rows, then on 100,000. If the same orders arrive every day, consider enforcing unique IDs in the database.

For your next experiment, keep the code in [Git](https://git-scm.com/book/en/v2) and give the project its own [Python environment](https://docs.python.org/3/library/venv.html). Run `git diff` before training. It's an easy way to spot an accidental change to the test split.

</details>

<details>
<summary><strong>Code review. An order arrives twice. When is it safe to skip it?</strong></summary>

Put one copy of order 7 at the end of a file and another at the start of the next one. A fresh `seen` dictionary for each file will double-count that order.

Import both batches into SQLite with `event_id` as the primary key. Skip exact repeats and flag conflicting amounts. Stop after committing the first batch, then replay both files.

You should have two rows and 1,000 in sales. Change the second copy of order 7 to 600. Report a conflict and keep the original 500. Why would `INSERT OR IGNORE` alone miss the problem?

</details>

---

> [!TIP]
> **[Go to chapter 2. The math behind a prediction](02_math.md)**

[All chapters](../../README.en.md#sections)
