from utils.puzzle_input import get_input

puzzle_input = get_input(year=2026, day=2)
pattern = "roygbv"

total, cur_pos = 0, 0
for c in puzzle_input:
    next_pos = pattern.index(c)
    total += (next_pos - cur_pos - 1) % 6 + 1
    cur_pos = next_pos

print(total)
