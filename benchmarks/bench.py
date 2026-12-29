"""Seven census tables for the CAPO abstract numbers. Stdlib only."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capo_vla_lab import (  # noqa: E402
    both_best_probability, certify_above, max_tasks_below,
    pooled_vs_mean_example, smallest_denominator, success_odds,
    task_sum_bounds, wilson, worst_task_floor,
)


def main():
    lo, hi = task_sum_bounds()
    print(f"[1] Tong 6 task trong [{float(lo)}, {float(hi)}) diem; "
          f"task te nhat >= {float(worst_task_floor())}%")
    print("[2] So task toi da duoi nguong:")
    for thr in (90, 80, 70, 60):
        m = max_tasks_below(thr)
        print(f"    < {thr}%: toi da {m} task -> it nhat {6 - m} task >= {thr}%")
    print(f"[3] Odds thanh cong 933/67 = {float(success_odds()):.2f}; "
          f"mau so nho nhat khop 93,3% la {smallest_denominator()}")
    print("[4] Wilson 95% neu moi task t trial (ti le 14/15):")
    for t in (10, 15, 20, 30, 50):
        n, k = 6 * t, round(14 * 6 * t / 15)
        a, b = wilson(k, n)
        print(f"    t={t:2d} n={n:3d} k={k:3d} CI [{a*100:.1f}; {b*100:.1f}]%")
    k, n = certify_above()
    print(f"[5] Chung nhan ti le that >90% (Wilson) can n>={n} trial tong "
          f"({n // 6}/task) o ti le quan sat 14/15")
    mean, pooled = pooled_vs_mean_example()
    print(f"[6] Trung binh theo task {float(mean)}% nhung gop trial "
          f"{pooled} = {float(pooled) * 100:.2f}% khi trial lech nhau")
    print("[7] Do choi: xac suat mot phuong phap dung dau ca hai tieu chi "
          "neu xep hang ngau nhien doc lap:")
    for m in range(2, 7):
        print(f"    {m} phuong phap: {both_best_probability(m)} "
              f"= {float(both_best_probability(m)) * 100:.2f}%")


if __name__ == "__main__":
    main()
