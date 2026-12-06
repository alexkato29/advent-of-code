from collections import defaultdict, deque
from math import isqrt

from utils.puzzle_input import get_input


def adj_list(puzzle: str) -> defaultdict[int, list[int]]:
    adj: defaultdict[int, list[int]] = defaultdict(list)
    for line in puzzle.splitlines():
        src_str, dests = line.split("-")
        src = int(src_str)
        for d in dests.split(","):
            d = int(d)
            adj[src].append(d)
            adj[d].append(src)

    return adj


def bfs(adj: defaultdict[int, list[int]], src: int) -> dict[int, int]:
    q = deque([(src, 0)])
    visited: set[int] = {src}
    levels: dict[int, int] = {}

    while q:
        src, dist = q.popleft()
        levels[src] = dist
        for dest in adj[src]:
            if dest not in visited:
                visited.add(dest)
                q.append((dest, dist + 1))

    return levels


adj = adj_list(get_input(year=2026, day=6))
corners = [k for k, v in adj.items() if len(v) == 2]
n = isqrt(len(adj))

dist_a = bfs(adj, corners[0])
dist_b = bfs(adj, next(c for c in corners if dist_a[c] == n - 1))
print(next(k for k in adj if dist_a[k] == dist_b[k] == n - 1))
