"""Run from the repository root with python lab/check_practice.py Snapshot."""

import unittest

from churn import Purchase, make_orders
from practice import backtest, shortlist, snapshot


class Snapshot(unittest.TestCase):
    def test_event_time_and_arrival_time(self):
        rows = [
            Purchase(1, 7, 39, 41),
            Purchase(2, 7, 40, 42),
            Purchase(3, 7, 127, 129),
            Purchase(4, 9, 129, 130),
            Purchase(5, 9, 130, 130),
        ]
        self.assertEqual(snapshot(rows, 130), {7: (3, 2)})
        self.assertEqual(snapshot(rows, 131), {7: (4, 1), 9: (1, 2)})

    def test_replay_and_two_real_orders_on_the_same_day(self):
        rows = [Purchase(1, 3, 7, 7), Purchase(1, 3, 7, 8), Purchase(2, 3, 7, 7)]
        self.assertEqual(snapshot(rows[::-1], 10), {3: (3, 2)})

    def test_conflicts_are_invisible_until_received(self):
        first = Purchase(8, 5, 9, 9)
        for correction in (Purchase(8, 6, 9, 10), Purchase(8, 5, 10, 10)):
            self.assertEqual(snapshot([correction, first], 10), {5: (1, 1)})
            with self.assertRaises(ValueError):
                snapshot([first, correction], 11)

    def test_empty_window(self):
        self.assertEqual(snapshot([Purchase(1, 4, 8, 9)], 99), {})


class Shortlist(unittest.TestCase):
    rows = {9: (26, 2), 5: (20, 2), 3: (20, 2), 2: (77, 1), 7: (8, 8)}
    risk = {(True, 2): 0.7, (True, 1): 0.3, (False, 6): 0.9}

    def test_opt_out_before_cutoff(self):
        self.assertEqual(shortlist(self.rows, self.risk, {7, 9}, 3), [3, 5, 2])

    def test_risk_then_age_then_id(self):
        for rows in [self.rows, dict(reversed(list(self.rows.items())))]:
            self.assertEqual(shortlist(rows, self.risk, set(), 3), [7, 9, 3])

    def test_unseen_group(self):
        self.assertEqual(shortlist(self.rows, {(True, 1): 0.3}, set(), 2), [9, 3])

    def test_capacity(self):
        for k in (-1, 0, 4):
            with self.assertRaises(ValueError):
                shortlist(self.rows, self.risk, {7, 9}, k)


class Backtest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.orders = make_orders()

    def test_full_feature_and_label_windows(self):
        with self.assertRaises(ValueError):
            backtest(self.orders, 121, 100, 212)
        with self.assertRaises(ValueError):
            backtest(self.orders, 180, 100, 211)
        self.assertEqual(backtest(self.orders, 122, 50, 154), (33, 34, 4))

    def test_retrain_at_each_cutoff(self):
        self.assertEqual(backtest(self.orders, 130, 100, 162), (64, 69, 39))
        self.assertEqual(backtest(self.orders, 180, 100, 212), (70, 56, 59))

    def test_capacity_and_input_order(self):
        self.assertEqual(backtest(self.orders[::-1], 151, 50, 212), (30, 32, 2))

    def test_future_purchase_changes_only_the_label(self):
        orders = [Purchase(1, 1, 80, 80), Purchase(2, 2, 85, 85)]
        self.assertEqual(backtest(orders, 130, 1, 162), (1, 1, 0))
        orders.append(Purchase(3, 1, 159, 161))
        self.assertEqual(backtest(orders, 130, 1, 162), (0, 0, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2, failfast=True)
