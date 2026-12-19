from collections import Counter, defaultdict
from fractions import Fraction

with open("input", "r") as fp:
    lines = [line.strip() for line in fp if line.strip()]

# Same three tables as part 1, but each name maps to a *list* of definitions:
# many names are defined twice, and a plain dict would silently drop one.
ats = defaultdict(list)       # point -> [(x, y), ...]
froms = defaultdict(list)     # point -> [((dx, dy), ref), ...]
betweens = defaultdict(list)  # point -> [(first, second), ...]

for line in lines:
    point, description = line.split(" is ")

    if description.startswith("at "):
        ats[point].append(tuple(int(v) for v in description[3:].split(",")))

    elif " from " in description:
        offset, ref = description.split(" from ")
        froms[point].append((tuple(int(v) for v in offset.split(",")), ref))

    elif description.startswith("between "):
        first, second = description[8:].split(" and ")
        betweens[point].append((first, second))


def equations():
    """Yield every line as a linear equation: ({name: coefficient}, (x, y))."""
    for point, coords in ats.items():
        for xy in coords:
            yield Counter({point: 1}), xy                  # P = xy

    for point, entries in froms.items():
        for offset, ref in entries:
            yield Counter({point: 1, ref: -1}), offset     # P - R = offset

    for point, entries in betweens.items():
        for first, second in entries:
            coeffs = Counter({point: 2})
            coeffs[first] -= 1
            coeffs[second] -= 1
            yield coeffs, (0, 0)                           # 2P - A - B = 0


def substitute(coeffs, rhs, name, formula):
    """Replace `name` in an equation with its formula (formula has name's coeff = 1)."""
    factor = coeffs.pop(name)
    formula_coeffs, formula_rhs = formula
    for other, c in formula_coeffs.items():
        if other != name:
            coeffs[other] = coeffs.get(other, 0) - factor * c
    rhs = tuple(r - factor * f for r, f in zip(rhs, formula_rhs))
    return {k: v for k, v in coeffs.items() if v}, rhs


# solved_for[name] = (coeffs, rhs): name + sum(coeffs[other] * other) = rhs.
# Invariant: a formula only mentions its own name plus names that have no
# formula yet (the still-free unknowns).
solved_for = {}

for coeffs, rhs in equations():
    coeffs = {k: Fraction(v) for k, v in coeffs.items() if v}
    rhs = tuple(Fraction(v) for v in rhs)
    print(coeffs)
    print(rhs)
    exit(0)

    # Rewrite the equation in terms of free unknowns only.
    for name in [n for n in coeffs if n in solved_for]:
        coeffs, rhs = substitute(coeffs, rhs, name, solved_for[name])

    if not coeffs:
        assert not any(rhs), "contradictory instructions"
        continue  # redundant line

    # Solve for one unknown...
    name = min(coeffs)
    scale = coeffs[name]
    formula = ({k: v / scale for k, v in coeffs.items()}, tuple(r / scale for r in rhs))

    # ...and substitute it into every earlier formula that mentions it,
    # keeping the invariant. This step is what untangles the loops.
    for other, (other_coeffs, other_rhs) in solved_for.items():
        if name in other_coeffs:
            solved_for[other] = substitute(dict(other_coeffs), other_rhs, name, formula)

    solved_for[name] = formula

# A name is pinned down when its formula mentions nothing but itself.
positions = {
    name: rhs for name, (coeffs, rhs) in solved_for.items() if coeffs.keys() == {name}
}

for target in ("SHOVEL", "X"):
    if target in positions:
        x, y = positions[target]
        print(f"{target}: {x},{y}")
    else:
        print(f"{target}: undetermined")
