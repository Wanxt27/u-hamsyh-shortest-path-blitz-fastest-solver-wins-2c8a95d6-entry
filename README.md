# Shortest Path Blitz: Fastest Solver Wins

[![Competition](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Wanxt27/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/rank.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Wanxt27/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/reward.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

make.fun entry for **Shortest Path Blitz: Fastest Solver Wins**
(`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`) — $2 top 3
($1.30 / $0.40 / $0.30).

## The solver

`main.py` (Python 3.13, stdlib only) answers single-source shortest path
queries on a large sparse directed graph with non-negative integer weights.
It reads the single case file in `/input/<id>.in` and writes one answer per
query to `/output/<id>.out` — exact minimum total weight as a decimal
integer, or `-1` when unreachable; `s == t` is `0`.

- Queries are grouped by source; each distinct source runs exactly one
  Dijkstra (binary heap) that stops as soon as its last target is settled.
- Answers are cached per (source, target) pair, so repeated queries are free.
- Distance and target arrays are allocated once and reused across sources
  via a per-source stamp, so a test with many sources never pays for a
  fresh N-sized list per source.
- Input is parsed in one pass (`map(int, data.split())` over the raw bytes);
  all arithmetic uses exact Python ints — path totals can exceed 2^53, so
  floats are never used.
- 0-weight edges and cycles, parallel edges, and self-loops are all handled
  by plain Dijkstra (non-negative weights).

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
