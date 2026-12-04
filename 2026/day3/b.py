from itertools import combinations

from utils.puzzle_input import get_input

trees: set[tuple[int, int]] = {
    (r, c)
    for r, line in enumerate(get_input(year=2026, day=3).splitlines())
    for c, ch in enumerate(line)
    if ch == "#"
}

total = 0
for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
    vert, hor = r2 - r1, c2 - c1
    if hor > 0 and (r1 - hor, c1 + vert) in trees and (r2 - hor, c2 + vert) in trees:
        total += 1

print(total)
