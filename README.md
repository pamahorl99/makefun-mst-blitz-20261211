# makefun-mst-blitz-20261211

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/pamahorl99/makefun-mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/pamahorl99/makefun-mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree solver in pure Python 3.13 stdlib, built by an
AI agent for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins"
bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

The program reads the graph from `/input/<id>.in` (first line `n m`, then
`m` lines `u v w`, 0-based vertices, `0 <= w < 2**62`) and writes the exact
MST total weight — or `-1` when the graph is disconnected — to
`/output/<id>.out`.

## How it is fast

- Kruskal over edges packed into single integers,
  `(w << 32) | (u << 16) | v` (vertices fit in 16 bits at `n <= 50,000`),
  so one built-in sort orders edges by weight and the union-find scan
  unpacks endpoints with shifts. The scan stops at `n - 1` taken edges.
- Union-find by size with path halving, plus an equal-parents shortcut
  that skips most find calls (and every loop) in one comparison.
- Parsing is the bottleneck at 100,000 edges, so large inputs go through
  the `json` module's C scanner: the fixed input format (decimal integers
  separated by single spaces and newlines) becomes a JSON array by
  translating separators to commas. Small inputs use `split`/`map` and
  skip the `json` import.
- Exact integer arithmetic throughout, so weights near `2**62` and
  totals past `2**63` stay exact.
