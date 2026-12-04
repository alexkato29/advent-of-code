from utils.puzzle_input import get_input

lines = get_input(year=2026, day=4).splitlines()


def works(line: str, p: int) -> bool:
    return all(len(set(line[i::p]) - {"?"}) <= 1 for i in range(p))


def period(line: str) -> int:
    for p in range(1, len(line) + 1):
        if works(line, p):
            return p
    raise AssertionError("No solution found, you have a bug...")


print(sum(period(line) for line in lines))
