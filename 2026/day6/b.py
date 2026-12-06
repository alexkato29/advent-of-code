from collections import defaultdict, deque
from itertools import product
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


def transform(
    coord: tuple[int, int],
    flip: bool,
    signx: int,
    signy: int,
    offsetx: int,
    offsety: int,
) -> tuple[int, int]:
    x, y = coord[::-1] if flip else coord
    return signx * x + offsetx, signy * y + offsety


TARGETS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

adj = adj_list(get_input(year=2026, day=6))
corners = [k for k, v in adj.items() if len(v) == 2]
n = isqrt(len(adj))

dist_a = bfs(adj, corners[0])
dist_b = bfs(adj, next(c for c in corners if dist_a[c] == n - 1))
local = {
    k: ((dist_a[k] + dist_b[k] - (n - 1)) // 2, (dist_a[k] - dist_b[k] + (n - 1)) // 2)
    for k in adj
}

for flip, signx, signy in product((False, True), (1, -1), (1, -1)):
    x, y = transform(local[1], flip, signx, signy, 0, 0)
    offsetx, offsety = TARGETS[1][0] - x, TARGETS[1][1] - y

    if all(
        transform(local[k], flip, signx, signy, offsetx, offsety) == TARGETS[k]
        for k in (2, 3)
    ):
        print(transform(local[2026], flip, signx, signy, offsetx, offsety))
