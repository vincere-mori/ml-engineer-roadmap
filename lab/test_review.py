import unittest

from churn import make_orders
from review import boundary, ranking, replay


class CallListTests(unittest.TestCase):
    def test_equal_scores_use_age_then_id(self):
        rows = {4: (21, 1), 8: (60, 1), 2: (21, 1)}
        risk = {(True, 1): 0.8}
        self.assertEqual(ranking(rows, risk, "learned"), [2, 4, 8])
        self.assertEqual(ranking(rows, risk, "age_tiebreak"), [8, 2, 4])

    def test_fixed_and_tied_seats(self):
        rows = {1: (45, 1), 2: (22, 2), 3: (20, 2), 4: (2, 2)}
        risk = {(True, 1): 0.9, (True, 2): 0.6, (False, 2): 0.1}
        self.assertEqual(boundary(rows, risk, {1, 3}, 2), (2, 1, 1, 2))

    def test_report_and_replacements(self):
        orders = make_orders()
        counts, ties, swaps = replay(orders, 180, 100)
        self.assertEqual(counts, {"recency": 70, "learned": 67, "age_tiebreak": 72})
        self.assertEqual(ties, (265, 100, 8, 100))
        self.assertEqual(swaps, (54, 40, 35))
        self.assertEqual(swaps[1] - swaps[2], counts["age_tiebreak"] - counts["learned"])

    def test_incomplete_windows_and_invalid_capacity(self):
        orders = make_orders()
        for day, k in [(121, 100), (181, 100), (180, 0), (130, 2001)]:
            with self.assertRaises(ValueError):
                replay(orders, day, k)
