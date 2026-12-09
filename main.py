"""Shortest Path Blitz solver: Dijkstra once per distinct query source.

Reads the single case file in /input/<id>.in, writes answers to
/output/<id>.out. Standard input is closed and standard output is not read,
so all I/O goes through those files. Exact Python ints throughout (path
totals can exceed 2**53); weights are non-negative, so Dijkstra with a
binary heap is exact.

Speed notes: queries are grouped by source; each source runs one Dijkstra
that stops as soon as its last target is settled. Distance and target
arrays are allocated once and reused across sources via a stamp (mark)
per source, so a test with many sources never pays for a fresh N-sized
list per source. Answers are cached per (source, target) pair, so repeated
queries cost nothing.
"""

import glob
import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_path = glob.glob("/input/*.in")[0]
    case_id = os.path.basename(in_path)[:-3]

    a = list(map(int, open(in_path, "rb").read().split()))
    n = a[0]
    m = a[1]
    q = a[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[a[i]].append((a[i + 1], a[i + 2]))
        i += 3

    by_source = {}
    for k in range(q):
        s = a[i]
        t = a[i + 1]
        i += 2
        group = by_source.get(s)
        if group is None:
            by_source[s] = [(t, k)]
        else:
            group.append((t, k))

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    want = [0] * n
    push = heappush
    pop = heappop
    mark = 0

    for s, qlist in by_source.items():
        mark += 1
        targets = {}
        for t, k in qlist:
            hit = targets.get(t)
            if hit is None:
                targets[t] = [k]
            else:
                hit.append(k)
        # s == t is distance 0 without any search.
        hit = targets.pop(s, None)
        if hit is not None:
            for k in hit:
                ans[k] = 0
        if not targets:
            continue
        for t in targets:
            want[t] = mark

        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        remaining = len(targets)
        while heap and remaining:
            d, u = pop(heap)
            if seen[u] != mark or dist[u] != d:
                continue
            if want[u] == mark:
                want[u] = 0
                for k in targets[u]:
                    ans[k] = d
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + case_id + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


main()
