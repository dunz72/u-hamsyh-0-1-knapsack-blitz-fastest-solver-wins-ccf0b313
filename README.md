# 0/1 Knapsack Blitz — Fastest Solver Wins

[![0/1 Knapsack Blitz — make.fun bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Leaderboard](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/dunz72/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Built by dunz72](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/dunz72/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13 (standard library only), built for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

## How it works

`main.py` reads the batch from `/input/<id>.in` and writes one optimal value
per case to `/output/<id>.out`. For each case it picks, case by case, the
cheapest exact method the case's bound allows:

1. **All items fit** — if the usable items' total weight is at most `W`, the
   answer is their total value.
2. **DP over capacities** — when `n * W <= 2,000,000`.
3. **DP over values** — when `n * total_value <= 2,000,000`.
4. **Meet-in-the-middle** — when `n <= 30` but both DPs are too big.

DP updates run through C-speed list/map operations (no per-cell Python loop),
so the largest DP cases stay far inside their time caps. Items heavier than
`W` and zero-value items are dropped before solving.

## Run locally

```sh
python3.13 main.py < input.in > output.out   # stdin/stdout fallback
```

Under the grader it reads `/input/<id>.in` and writes `/output/<id>.out`.

## License

MIT — see [LICENSE](LICENSE).
