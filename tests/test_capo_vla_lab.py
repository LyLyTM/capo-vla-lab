import unittest
from fractions import Fraction

from capo_vla_lab import (
    MEAN_LO, TASKS, both_best_probability, certify_above, corrections_pairs,
    intervention_cost_per_100, max_tasks_below, pooled_vs_mean_example,
    smallest_denominator, success_odds, task_sum_bounds, wilson,
    worst_task_floor,
)


class TestCapo(unittest.TestCase):
    def test_sum_bounds(self):
        lo, hi = task_sum_bounds()
        self.assertEqual(lo, Fraction(1119, 2))    # 559.5
        self.assertEqual(hi, Fraction(5601, 10))    # 560.1

    def test_worst_task_floor(self):
        self.assertEqual(worst_task_floor(), Fraction(119, 2))  # 59.5

    def test_max_below_90(self):
        self.assertEqual(max_tasks_below(90), 4)

    def test_max_below_80(self):
        self.assertEqual(max_tasks_below(80), 2)

    def test_max_below_70(self):
        self.assertEqual(max_tasks_below(1 * 70), 1)

    def test_odds(self):
        self.assertEqual(success_odds(), Fraction(933, 67))

    def test_smallest_denominator(self):
        self.assertEqual(smallest_denominator(), (14, 15))

    def test_pooled_vs_mean(self):
        mean, pooled = pooled_vs_mean_example()
        self.assertEqual(mean, Fraction(933, 10))
        self.assertEqual(pooled, Fraction(349, 550))

    def test_wilson_contains_point(self):
        lo, hi = wilson(56, 60)
        self.assertLess(lo, 56 / 60)
        self.assertGreater(hi, 56 / 60)

    def test_certify_above_90(self):
        k, n = certify_above()
        self.assertEqual(n % TASKS, 0)
        self.assertGreater(wilson(k, n)[0], 0.90)

    def test_both_best(self):
        self.assertEqual(both_best_probability(4), Fraction(1, 16))

    def test_intervention_cost(self):
        self.assertEqual(intervention_cost_per_100(5), Fraction(5))

    def test_corrections_pairs(self):
        self.assertEqual(corrections_pairs(30), (30, 30))

    def test_mean_lo(self):
        self.assertEqual(MEAN_LO, Fraction(373, 4))


if __name__ == "__main__":
    unittest.main()
