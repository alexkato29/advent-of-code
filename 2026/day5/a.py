from collections import deque

from utils.puzzle_input import get_input


def apply_action(a: str, n: int) -> int:
    if len(a) == 1:
        return int(str(n) + a)
    elif a[0] == "*":
        return n * int(a[1])
    elif a[0] == "/":
        return n // int(a[1])
    elif a == "oct":
        return int(oct(n)[2:])
    elif a == "bksp":
        return n // 10
    else:
        return int(str(n).replace(a[0], a[3]))


actions = [s[1:-1] for s in get_input(year=2026, day=5).split(" ")]

visited: set[int] = set()
q = deque([(0, 0)])

while q:
    n, presses = q.popleft()
    if presses < 3:
        for a in actions:
            res = apply_action(a, n)
            if res not in visited:
                visited.add(res)
                q.append((res, presses + 1))

print(sum(visited))
