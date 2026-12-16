# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun competition](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![make.fun rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/vickyair1/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![make.fun reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/vickyair1/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun bounty [32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

`main.py` reads one test case from `/input/<id>.in` — T weighted directed
road networks, each with start hubs — and writes to `/output/<id>.out` one
line per map: the count of nodes reachable from the nearest hub and the sum
of their shortest distances.

## Approach

- Whole-input C parsing with `list(map(int, data.split()))`.
- Roads packed as single integers (`weight << 13 | target`) in adjacency
  lists; heap entries packed the same way (`distance << 13 | node`) through
  the C `_heapq` module.
- Multi-source Dijkstra from all hubs at once, accumulating the reachable
  count and distance sum as nodes settle, stopping once every node settled.
- Small-weight maps (sampled road lengths all ≤ 10) switch to per-distance
  buckets, so the heap holds only distinct distances — a win on zero-length
  and grid-like maps. Both paths are exact.
- Cyclic GC disabled: many short-lived lists, no reference cycles.

## License

MIT — see [LICENSE](LICENSE).
