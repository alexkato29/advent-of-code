from typing import Literal

from utils.puzzle_input import get_input

Coord = tuple[int, int]

class Node:
    def __init__(self, prompt: str) -> None:
        self.deps: list[str] = []
        self.coords: Coord | None = None
        self.relationship: Literal["exact", "offset", "between"]
        words = prompt.split()
        match words:
            case [name, "is", "at", coords]:
                self.name = name
                self.coords = self._parse_coord(coords)
                self.relationship = "exact"
            case [name, "is", offset, "from", other]:
                self.name = name
                self.offset = self._parse_coord(offset)
                self.deps = [other]
                self.relationship = "offset"
            case [name, "is", "between", a, "and", b]:
                self.name = name
                self.deps = [a, b]
                self.relationship = "between"
            case _:
                raise ValueError(words)

    def _parse_coord(self, coord: str) -> Coord:
        c = coord.split(",")
        return (int(c[0]), int(c[1]))

    def __repr__(self) -> str:
        return f"Node({self.name}, {self.relationship}, {self.coords}, {self.deps})"


def compute(name: str, lookup: dict[str, Node]) -> Coord:
    n = lookup[name]
    match n.relationship:
        case "exact":
            assert n.coords is not None
            return n.coords
        case "between":
            a, b = n.deps
            c1 = compute(a, lookup)
            c2 = compute(b, lookup)
            return ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
        case "offset":
            rel = compute(n.deps[0], lookup)
            return (rel[0] + n.offset[0], rel[1] + n.offset[1])


lookup: dict[str, Node] = {}
puzzle = get_input(year=2026, day=7).splitlines()
for line in puzzle:
    n = Node(line)
    lookup[n.name] = n

print(compute("RHD", lookup))
