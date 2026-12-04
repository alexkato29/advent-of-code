from itertools import combinations, groupby

from utils.puzzle_input import get_input

trees: set[tuple[int, int]] = {
    (r, c)
    for r, line in enumerate(get_input(year=2026, day=3).splitlines())
    for c, ch in enumerate(line)
    if ch == "#"
}

total = 0
for r, row_trees in groupby(sorted(trees), key=lambda t: t[0]):
    for (_, c1), (_, c2) in combinations(row_trees, 2):
        diff = c2 - c1
        if (r - diff, c1) in trees and (r - diff, c2) in trees:
            total += 1

print(total)
