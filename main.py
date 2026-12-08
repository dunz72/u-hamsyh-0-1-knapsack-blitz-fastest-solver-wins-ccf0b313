"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads one batch file from /input/<id>.in and writes one answer per case to
/output/<id>.out (falls back to stdin/stdout when /input does not exist).
For every case it picks, case by case, the cheapest exact method the case's
bound allows: all-items-fit sum, DP over capacities, DP over values, or
meet-in-the-middle. DP updates run through C-speed list/map operations so
the large DP cases stay far inside their time caps.
"""

import os
import sys
from bisect import bisect_right

DP_CELL_LIMIT = 2_000_000


def read_batch():
    """Return (input stem or None, raw bytes) from /input or stdin."""
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = sorted(os.listdir(in_dir))
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            return os.path.splitext(names[0])[0], f.read()
    return None, sys.stdin.buffer.read()


def write_answers(stem, answers):
    """Write one answer per line to /output/<stem>.out, or stdout."""
    text = "\n".join(map(str, answers)) + "\n"
    if stem is None:
        sys.stdout.write(text)
        return
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write(text)


def parse_cases(nums):
    """Yield (W, [(weight, value), ...]) for every case in the int stream."""
    it = iter(nums)
    t = next(it)
    for _ in range(t):
        n = next(it)
        W = next(it)
        items = [(next(it), next(it)) for _ in range(n)]
        yield W, items


def usable_items(items, W):
    """Drop items heavier than W and zero-value items (they never help)."""
    return [(w, v) for w, v in items if w <= W and v > 0]


def case_totals(items):
    """Return (total weight, total value) of the usable items."""
    total_weight = 0
    total_value = 0
    for w, v in items:
        total_weight += w
        total_value += v
    return total_weight, total_value


def dp_over_capacity(items, W):
    """Max value with total weight <= W; cost ~ n * W cell operations."""
    dp = [0] * (W + 1)
    for w, v in items:
        cand = [x + v for x in dp[:W + 1 - w]]
        dp[w:] = map(max, dp[w:], cand)
    return dp[W]


def dp_over_value(items, total_value, W):
    """Max value with total weight <= W; cost ~ n * total_value operations."""
    INF = 1 << 62
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        cand = [x + w for x in dp[:total_value + 1 - v]]
        dp[v:] = map(min, dp[v:], cand)
    # Scan down from the top: the answer is usually near total_value,
    # so this exits after only a few steps in the common case.
    return next((value for value in range(total_value, -1, -1)
                 if dp[value] <= W), 0)


def subset_sums(part, W):
    """All (weight, value) sums of subsets of part that fit in W."""
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def prune_dominated(pairs):
    """Keep only Pareto-optimal (weight, value) pairs, weight ascending."""
    pairs.sort()
    weights = []
    values = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            weights.append(w)
            values.append(v)
    return weights, values


def meet_in_the_middle(items, W):
    """Exact meet-in-the-middle for n <= 30 with huge W and huge values."""
    half = len(items) // 2
    left_weights, left_values = prune_dominated(subset_sums(items[:half], W))
    right_weights, right_values = prune_dominated(
        subset_sums(items[half:], W))
    ans = 0
    for w, v in zip(left_weights, left_values):
        i = bisect_right(right_weights, W - w) - 1
        if i >= 0:
            total = v + right_values[i]
            if total > ans:
                ans = total
    return ans


def pick_method(n, W, total_value):
    """Cheapest exact method this case's bound allows."""
    cost_w = n * W
    cost_v = n * total_value
    if cost_w <= DP_CELL_LIMIT and cost_w <= cost_v:
        return "capacity"
    if cost_v <= DP_CELL_LIMIT:
        return "value"
    if cost_w <= DP_CELL_LIMIT:
        return "capacity"
    return "meet"


def solve_case(items, W):
    """items: usable (weight, value) pairs; returns the optimal value."""
    if not items:
        return 0
    total_weight, total_value = case_totals(items)
    if total_weight <= W:
        return total_value
    method = pick_method(len(items), W, total_value)
    if method == "capacity":
        return dp_over_capacity(items, W)
    if method == "value":
        return dp_over_value(items, total_value, W)
    return meet_in_the_middle(items, W)


def solve_all(nums):
    """Solve every case of the parsed batch, in input order."""
    return [solve_case(usable_items(items, W), W)
            for W, items in parse_cases(nums)]


def main():
    stem, data = read_batch()
    answers = solve_all(list(map(int, data.split())))
    write_answers(stem, answers)


if __name__ == "__main__":
    main()
