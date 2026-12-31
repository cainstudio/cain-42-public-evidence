"""The tasks: what each function should do, as a plain reference. CAIN saw only 8 examples of each, never this file."""
import random

# name: (input types, output type, what is wanted). The writer sees only examples of it.
LEARN = {
    "total": ("L", "I", lambda x: sum(x)), "largest_gap": ("L", "I", lambda x: max(x) - min(x)), "double_all": ("L", "L", lambda x: [v * 2 for v in x]), "evens": ("L", "L", lambda x: [v for v in x if v % 2 == 0]),
    "positives": ("L", "L", lambda x: [v for v in x if v > 0]), "descending": ("L", "L", lambda x: sorted(x, reverse=True)), "distinct": ("L", "L", lambda x: sorted(set(x))), "squares": ("L", "L", lambda x: [v * v for v in x]),
    "steps": ("L", "L", lambda x: [b - a for a, b in zip(x, x[1:])]), "running_total": ("L", "L", lambda x: [sum(x[:i + 1]) for i in range(len(x))]), "without_ends": ("L", "L", lambda x: x[1:-1]), "above": ("LI", "L", lambda x, k: [v for v in x if v > k]),
    "count_distinct": ("L", "I", lambda x: len(set(x))), "sum_of_squares": ("L", "I", lambda x: sum(v * v for v in x)), "second_largest": ("L", "I", lambda x: sorted(x)[-2]), "clip_low": ("L", "L", lambda x: [max(v, 0) for v in x]),
    "shift_to_zero": ("L", "L", lambda x: [v - min(x) for v in x]), "sum_positive": ("L", "I", lambda x: sum(v for v in x if v > 0)), "absolute": ("L", "L", lambda x: [abs(v) for v in x]), "smallest_distinct_first": ("LI", "L", lambda x, k: sorted(set(x))[:max(k, 0)] if k >= 0 else sorted(set(x))[:k]),
}
FINAL = {
    "sum_of_distinct": ("L", "I", lambda x: sum(set(x))), "largest_step": ("L", "I", lambda x: max(b - a for a, b in zip(x, x[1:]))), "second_smallest_distinct_sum": ("L", "I", lambda x: sum(sorted(set(x))[:2])), "sum_even_squares": ("L", "I", lambda x: sum(v * v for v in x if v % 2 == 0)),
    "range_of_distinct_squares": ("L", "I", lambda x: max(v * v for v in x) - min(v * v for v in x)), "best_prefix": ("L", "I", lambda x: max(sum(x[:i + 1]) for i in range(len(x)))), "total_movement": ("L", "I", lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))),
    "descending_distinct": ("L", "L", lambda x: sorted(set(x), reverse=True)), "running_total_of_positive": ("L", "L", lambda x: (lambda p: [sum(p[:i + 1]) for i in range(len(p))])([v for v in x if v > 0])), "steps_of_sorted": ("L", "L", lambda x: (lambda s: [b - a for a, b in zip(s, s[1:])])(sorted(x))),
    "largest_gap_in_sorted": ("L", "I", lambda x: (lambda s: max(b - a for a, b in zip(s, s[1:])))(sorted(x))), "count_above": ("LI", "I", lambda x, k: sum(v > k for v in x)), "sum_above": ("LI", "I", lambda x, k: sum(v for v in x if v > k)), "sum_distinct_above": ("LI", "I", lambda x, k: sum(v for v in set(x) if v > k)),
    "distinct_even_desc": ("L", "L", lambda x: sorted({v for v in x if v % 2 == 0}, reverse=True)), "second_difference": ("L", "L", lambda x: (lambda d: [b - a for a, b in zip(d, d[1:])])([b - a for a, b in zip(x, x[1:])])), "middle_total": ("L", "I", lambda x: sum(x[1:-1])), "spread_of_positive_count": ("L", "I", lambda x: len([v for v in x if v > 0]) * (max(x) - min(x))),
    "squared_deviation_from_min": ("L", "I", lambda x: sum((v - min(x)) ** 2 for v in x)), "largest_drop_from_peak": ("L", "I", lambda x: max(max(x[:i + 1]) - x[i] for i in range(len(x)))), "median_of_three_ends": ("L", "I", lambda x: sorted([x[0], x[-1], x[len(x) // 2]])[1]), "is_sorted_steps": ("L", "I", lambda x: sum(a <= b for a, b in zip(x, x[1:]))),
}

LEARN.update({
    "peak_so_far": ("L", "L", lambda x: [max(x[:i + 1]) for i in range(len(x))]), "low_so_far": ("L", "L", lambda x: [min(x[:i + 1]) for i in range(len(x))]), "peak_still_to_come": ("L", "L", lambda x: [max(x[i:]) for i in range(len(x))]),
    "low_still_to_come": ("L", "L", lambda x: [min(x[i:]) for i in range(len(x))]), "below_peak": ("L", "L", lambda x: [max(x[:i + 1]) - x[i] for i in range(len(x))]), "sum_from_here": ("L", "L", lambda x: [sum(x[i:]) for i in range(len(x))]),
    "lower_wall": ("L", "L", lambda x: [min(max(x[:i + 1]), max(x[i:])) for i in range(len(x))]), "above_low": ("L", "L", lambda x: [x[i] - min(x[:i + 1]) for i in range(len(x))]),
})
ADVANCED = {   # well-known harder problems; none of them is ever used for learning
    "trapped_rain_water": ("L", "I", lambda x: sum(min(max(x[:i + 1]), max(x[i:])) - x[i] for i in range(len(x)))), "best_single_trade": ("L", "I", lambda x: max(x[j] - x[i] for i in range(len(x)) for j in range(i, len(x)))),
    "largest_subarray_sum": ("L", "I", lambda x: max(sum(x[i:j]) for i in range(len(x)) for j in range(i + 1, len(x) + 1))), "largest_drawdown_of_total": ("L", "I", lambda x: (lambda p: max(max(p[:i + 1]) - p[i] for i in range(len(p))))([sum(x[:i + 1]) for i in range(len(x))])),
    "smallest_subarray_sum": ("L", "I", lambda x: min(sum(x[i:j]) for i in range(len(x)) for j in range(i + 1, len(x) + 1))), "deepest_water": ("L", "I", lambda x: max(min(max(x[:i + 1]), max(x[i:])) - x[i] for i in range(len(x)))),
    "worst_loss": ("L", "I", lambda x: min(x[j] - x[i] for i in range(len(x)) for j in range(i, len(x)))), "water_after_removing_repeats_twice": ("L", "I", lambda x: 2 * sum(min(max(x[:i + 1]), max(x[i:])) - x[i] for i in range(len(x)))),
    "trade_minus_drawdown": ("L", "I", lambda x: max(x[j] - x[i] for i in range(len(x)) for j in range(i, len(x))) - max(x[i] - x[j] for i in range(len(x)) for j in range(i, len(x)))), "longest_rising_run": ("L", "I", lambda x: max(j - i for i in range(len(x)) for j in range(i + 1, len(x) + 1) if all(a < b for a, b in zip(x[i:j], x[i + 1:j])))),
    "number_of_inversions": ("L", "I", lambda x: sum(x[i] > x[j] for i in range(len(x)) for j in range(i, len(x)))), "best_two_far_apart": ("L", "I", lambda x: max(x[i] + x[j] for i in range(len(x)) for j in range(i + 2, len(x)))),
}


def draw(types, r): return tuple([r.randint(-9, 12) for _ in range(r.randint(3, 8))] if t == "L" else r.randint(-3, 6) for t in types)
