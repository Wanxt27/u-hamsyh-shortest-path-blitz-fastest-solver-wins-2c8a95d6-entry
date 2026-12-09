"""Shortest Path Blitz solver: Dijkstra once per distinct query source.

Reads the single case file in /input/<id>.in, writes answers to
/output/<id>.out. Standard input is closed and standard output is not read,
so all I/O goes through those files. Exact Python ints throughout (path
totals can exceed 2**53); weights are non-negative, so Dijkstra with a
binary heap is exact.
"""

import glob
import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_paths = glob.glob("/input/*.in")
    in_path = in_paths[0]
    case_id = os.path.basename(in_path)[:-3]

    nums = list(map(int, open(in_path, "rb").read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    by_source = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s in by_source:
            by_source[s].append((t, i))
        else:
            by_source[s] = [(t, i)]

    ans = [-1] * q
    push = heappush
    pop = heappop

    for s, qlist in by_source.items():
        targets = {}
        for t, i in qlist:
            if t in targets:
                targets[t].append(i)
            else:
                targets[t] = [i]
        # s == t is distance 0 without any search.
        if s in targets:
            for i in targets.pop(s):
                ans[i] = 0
        if not targets:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(targets)
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            hit = targets.pop(u, None)
            if hit is not None:
                for i in hit:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + case_id + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


main()
