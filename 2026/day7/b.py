from fractions import Fraction

from utils.puzzle_input import get_input

Num = int | Fraction
Coord = tuple[Num, Num]
Equation = tuple[dict[str, Num], Coord]


def parse_coord(coord: str) -> Coord:
    c = coord.split(",")
    return (int(c[0]), int(c[1]))


def parse_input(input: str) -> list[Equation]:
    equations: list[Equation] = []
    for line in input.splitlines():
        words = line.split()
        match words:
            case [name, "is", "at", coords]:
                equations.append(({name: 1}, parse_coord(coords)))
            case [name, "is", offset, "from", other]:
                equations.append(({name: 1, other: -1}, parse_coord(offset)))
            case [name, "is", "between", a, "and", b]:
                equations.append(({name: 2, a: -1, b: -1}, (0, 0)))
            case _:
                raise ValueError(words)
    return equations


def eliminate(eq: Equation, name: str, pivot: Equation) -> Equation:
    o_coeffs, o_constant = eq
    p_coeffs, p_constant = pivot
    f = o_coeffs[name]

    new_constant: Coord = (
        o_constant[0] - f * p_constant[0],
        o_constant[1] - f * p_constant[1]
    )
    new_coeffs = dict(o_coeffs)
    for k, v in p_coeffs.items():
        new_coeffs[k] = new_coeffs.get(k, 0) - f * v
        if not new_coeffs[k]:
            del new_coeffs[k]

    return (new_coeffs, new_constant)


def solve(equations: list[Equation]) -> dict[str, Equation]:
    pivots: dict[str, Equation] = {}
    for eq in equations:
        for name in list(eq[0]):
            if name in pivots:
                eq = eliminate(eq, name, pivots[name])

        row, const = eq
        if not row:
            continue

        name = next(iter(row))
        f = Fraction(row[name])
        pivot: Equation = (
            {k: v / f for k, v in row.items()},
            (const[0] / f, const[1] / f)
        )

        for other_name, other_eq in pivots.items():
            if name in other_eq[0]:
                pivots[other_name] = eliminate(other_eq, name, pivot)
        pivots[name] = pivot
    return pivots


pivots = solve(parse_input(get_input(year=2026, day=7)))
print(pivots["X"])
