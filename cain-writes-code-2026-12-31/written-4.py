"""Written by CAIN-42 from examples. Repeat 4; every function passed a separate check on new inputs."""
from itertools import accumulate


def total(xs):
    return sum(xs)


def largest_gap(xs):
    return max([v - min(xs) for v in xs])


def double_all(xs):
    return [v * 2 for v in xs]


def evens(xs):
    return [v for v in xs if v % 2 == 0]


def positives(xs):
    return [v for v in xs if v > 0]


def descending(xs):
    return sorted(xs)[::-1]


def distinct(xs):
    return sorted(set(xs))


def squares(xs):
    return [a * b for a, b in zip(xs, xs)]


def steps(xs):
    return [a - b for a, b in zip(xs[1:], xs)]


def running_total(xs):
    return list(accumulate(xs))


def without_ends(xs):
    return xs[:-1][1:]


def above(xs, k):
    return [v for v in xs if v > k]


def count_distinct(xs):
    return len(sorted(set(xs)))


def sum_of_squares(xs):
    return sum([a * b for a, b in zip(xs, xs)])


def second_largest(xs):
    return max(sorted(xs)[:-1])


def clip_low(xs):
    return [max(v, 0) for v in xs]


def shift_to_zero(xs):
    return [v - min(xs) for v in xs]


def sum_positive(xs):
    return sum([v for v in xs if v > 0])


def smallest_distinct_first(xs, k):
    return sorted(set(xs))[:k]


def peak_so_far(xs):
    return list(accumulate(xs, max))


def low_so_far(xs):
    return list(accumulate(xs, min))


def peak_still_to_come(xs):
    return list(accumulate(xs[::-1], max))[::-1]


def low_still_to_come(xs):
    return sorted(list(accumulate(xs[::-1], min)))


def below_peak(xs):
    return [a - b for a, b in zip(list(accumulate(xs, max)), xs)]


def sum_from_here(xs):
    return list(accumulate(xs[::-1]))[::-1]


def above_low(xs):
    return [a - b for a, b in zip(xs, list(accumulate(xs, min)))]
