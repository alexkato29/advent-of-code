from collections import Counter
from heapq import nsmallest
from math import prod

from utils.puzzle_input import get_input

puzzle_input: str = get_input(year=2026, day=1)
counts = Counter(map(int, puzzle_input.split()))

least_common = nsmallest(3, counts.items(), key=lambda kv: kv[1])
print(prod(val for val, _ in least_common))
