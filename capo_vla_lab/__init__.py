"""Census analysis of the numbers in the CAPO abstract (arXiv:2612.44465).

Only the abstract was read: six real-world manipulation tasks, highest mean
autonomous success 93.3%, lowest intervention rate among evaluated methods.
No trial counts, per-task rates, baseline numbers, or intervention rate are
given, so this package formalises what the two published numbers alone prove
(exact Fractions) and what they leave open.
"""
from fractions import Fraction
import math

TASKS = 6
MEAN_PCT = Fraction(933, 10)          # 93.3 (%)
# 93.3 rounded to one decimal => true mean in [93.25, 93.35)
MEAN_LO = Fraction(373, 4)            # 93.25
MEAN_HI = Fraction(1867, 20)          # 93.35 (exclusive)


def task_sum_bounds():
    """Sum of the six per-task percentages implied by the rounded mean."""
    return TASKS * MEAN_LO, TASKS * MEAN_HI


def worst_task_floor():
    """Lower bound on the worst task: the other five are at most 100 each."""
    return task_sum_bounds()[0] - 100 * (TASKS - 1)


def max_tasks_below(threshold_pct):
    """Most tasks that can sit strictly below a threshold given the mean."""
    m = 0
    while True:
        cand = m + 1
        # cand tasks just below threshold, the rest at 100: supremum of mean
        sup_mean = (100 * (TASKS - cand) + threshold_pct * cand) / TASKS
        if sup_mean >= MEAN_LO:
            m = cand
        else:
            return m


def success_odds():
    p = MEAN_PCT / 100
    return p / (1 - p)


def smallest_denominator(pct=MEAN_PCT, digits=1):
    """Smallest k/n whose percentage rounds (half-up interval) to pct."""
    half = Fraction(1, 2 * 10 ** digits)
    lo, hi = pct - half, pct + half
    n = 1
    while True:
        for k in range(n + 1):
            if lo <= Fraction(100 * k, n) < hi:
                return k, n
        n += 1


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - h) / d, (c + h) / d


def pooled_vs_mean_example():
    """Same 93.3 task-mean, very different pooled rate (unequal trials).

    Five tasks at 100% with 10 trials each, one task at 59.8% (299/500)
    with 500 trials: task-mean is exactly 93.3, pooled is 349/550.
    """
    rates = [Fraction(100)] * 5 + [Fraction(299, 5)]
    mean = sum(rates) / TASKS
    pooled = Fraction(5 * 10 + 299, 5 * 10 + 500)
    return mean, pooled


def certify_above(target=0.90, ratio=Fraction(14, 15)):
    """Smallest total n (multiples of 6 tasks) whose Wilson lower bound,
    at the observed 14/15 rate, exceeds target."""
    n = TASKS
    while True:
        k = round(ratio * n)
        if wilson(k, n)[0] > target:
            return k, n
        n += TASKS


def both_best_probability(methods):
    """Toy: if rankings on success and intervention were independent and
    random among `methods` methods, P(one method is best on both)."""
    return Fraction(1, methods * methods)


def intervention_cost_per_100(rate_pct):
    """Human interventions per 100 episodes at a given intervention rate."""
    return Fraction(rate_pct)


def corrections_pairs(corrections):
    """Each human correction yields one comparative (chosen, rejected) pair
    for CVL, plus one outcome-labelled action value."""
    return corrections, corrections
