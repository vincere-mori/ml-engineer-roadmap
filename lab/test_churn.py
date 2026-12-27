import unittest

from churn import Purchase, churned, features, fit, precision_at_k


class ChurnTests(unittest.TestCase):
    def test_late_purchase(self):
        orders = [Purchase(1, 10, 87, 90)]
        self.assertEqual(features(orders, 90), {})
        self.assertEqual(features(orders, 91), {10: (4, 1)})

    def test_replay_has_no_effect(self):
        order = Purchase(1, 10, 89, 89)
        self.assertEqual(features([order, order], 90), {10: (1, 1)})

    def test_history_window(self):
        orders = [Purchase(1, 10, 0, 0), Purchase(2, 20, 1, 1)]
        self.assertEqual(features(orders, 91), {20: (90, 1)})

    def test_future_orders_only_change_labels(self):
        orders = [Purchase(1, 10, 88, 88)]
        future = [Purchase(2, 10, 90, 90), Purchase(3, 20, 120, 120)]
        self.assertEqual(features(orders, 90), features(orders + future, 90))
        self.assertEqual(churned(orders + future, 90, [10, 20]), {20})

    def test_smoothed_group_rates(self):
        rows = {1: (7, 2), 2: (8, 2), 3: (30, 1)}
        self.assertEqual(fit(rows, {3}), {(False, 2): 0.25, (True, 1): 2 / 3})

    def test_precision_and_tie_break(self):
        self.assertEqual(precision_at_k({3: 0.5, 2: 0.9, 1: 0.5}, {1}, 2), 0.5)
