"""Fastest multi-source Dijkstra for the 32 road networks bounty.

Reads one test case from /input/<id>.in and writes one answer line per map
(reachable-node count and sum of nearest-hub distances) to /output/<id>.out.

Speed choices, all standard library:
- The whole input is parsed in C: list(map(int, data.split())).
- Roads are packed into single integers (weight << 13 | target, since
  N <= 5000 < 8192) in per-node adjacency lists built by a tight index loop.
- Heap entries are packed integers too (distance << 13 | node) and pushed /
  popped through the C _heapq module, avoiding the heapq.py compile cost.
  Relaxing an edge is then one packed addition: the settled key with its
  node bits cleared (k - u == distance << 13) plus the packed edge
  (weight << 13 | target) is exactly the neighbour's packed heap key,
  since target < 8192 cannot carry into the weight bits.
- When a sample of a map's road lengths is tiny (max <= 10), nodes are
  grouped into per-distance buckets instead: the heap then only holds the
  distinct distances present, which wins on zero-length / small-weight maps.
  The choice is a heuristic only; both paths are exact Dijkstra.
- Count and distance sum are accumulated when a node settles, so there is
  no final scan over the distance array, and settling every node stops early.
- The cyclic garbage collector is disabled: the program builds many short
  lived lists and no reference cycles, so collection scans are pure overhead.
"""

import gc
from _heapq import heappop, heappush, heapify

gc.disable()

INF = 1 << 62


def solve(data):
    push = heappush
    pop = heappop
    nums = list(map(int, data.split()))
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        adj = [[] for _ in range(n)]
        start = i
        end = i + 3 * m
        while i < end:
            adj[nums[i]].append(nums[i + 2] << 13 | nums[i + 1])
            i += 3
        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        cnt = 0
        tot = 0
        # Roads are listed in random order, so the first lengths sampled
        # say whether this is a small-weight map worth bucketing.
        if m and max(nums[start + 2:start + 2 + 3 * min(m, 128):3]) <= 10:
            buckets = {0: hubs}
            heap = [0]
            while heap:
                d = pop(heap)
                bucket = buckets.pop(d)
                idx = 0
                while idx < len(bucket):
                    u = bucket[idx]
                    idx += 1
                    if d != dist[u]:
                        continue
                    cnt += 1
                    tot += d
                    for e in adj[u]:
                        v = e & 8191
                        nd = d + (e >> 13)
                        if nd < dist[v]:
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                push(heap, nd)
                            else:
                                b.append(v)
                if cnt == n:
                    break
        else:
            heap = hubs
            heapify(heap)
            while heap:
                k = pop(heap)
                u = k & 8191
                d = k >> 13
                if d != dist[u]:
                    continue
                cnt += 1
                tot += d
                if cnt == n:
                    break
                d13 = k - u
                for e in adj[u]:
                    v = e & 8191
                    kk = d13 + e
                    nd = kk >> 13
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, kk)
        out.append(f"{cnt} {tot}")
    return "\n".join(out) + "\n"


def main():
    from os import listdir

    try:
        name = listdir("/input")[0]
    except OSError:
        # Local sample check only; the graders always provide /input.
        import sys

        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
