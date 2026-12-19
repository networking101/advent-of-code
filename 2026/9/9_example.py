import sys

with open(sys.argv[1] if len(sys.argv) > 1 else "input") as fp:
    grid = [line.strip() for line in fp if line.strip()]

H, W = len(grid), len(grid[0])
cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

# ---------------------------------------------------------------------------
# 1. Change the question: instead of "what shape is each tile?", ask
#    "is the link between two neighbouring tiles used or not?"
#    Every link is None (unknown), True (used) or False (not used).
#    A tile's shape is just which 2 of its 4 links are used.
# ---------------------------------------------------------------------------
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
shape_links = {"|": {UP, DOWN}, "-": {LEFT, RIGHT}, "F": {DOWN, RIGHT},
               "7": {DOWN, LEFT}, "L": {UP, RIGHT}, "J": {UP, LEFT}}
links_shape = {frozenset(v): k for k, v in shape_links.items()}

cells = [(j, i) for j in range(H) for i in range(W) if grid[j][i] != "#"]


def link(cell, d):
    """Canonical key for the link from `cell` in direction `d`."""
    (j, i), (dj, di) = cell, d
    other = (j + dj, i + di)
    return min(cell, other), max(cell, other)


def neighbour(cell, d):
    return cell[0] + d[0], cell[1] + d[1]


class Contradiction(Exception):
    pass


class State:
    def __init__(self):
        self.links = {}                       # link -> True/False/None
        self.end = {c: c for c in cells}      # path end -> the other end
        self.used = 0                         # number of True links

    def copy(self):
        s = State.__new__(State)
        s.links, s.end, s.used = dict(self.links), dict(self.end), self.used
        return s

    # -----------------------------------------------------------------------
    # 2. Setting a link. The only rule here is "no small loops": every used
    #    link joins two path pieces. If it would close a piece into a loop
    #    before every tile is used, it is not allowed.
    # -----------------------------------------------------------------------
    def set(self, key, value, todo):
        current = self.links[key]
        if current is not None:
            if current != value:
                raise Contradiction
            return
        self.links[key] = value
        todo.extend(key)                      # both tiles must be re-checked
        if not value:
            return

        a, b = key
        ea, eb = self.end[a], self.end[b]     # far ends of the two pieces
        self.used += 1
        if ea == b:                           # same piece: this closes a loop
            if self.used != len(cells):
                raise Contradiction           # ...too early
            return
        self.end[ea], self.end[eb] = eb, ea   # join the two pieces

        # If the two far ends are next to each other, the link between them
        # would close a small loop, so it must be unused (unless it's the
        # final link of the whole circuit).
        # (Skip it when the piece is just a and b: then that link is this one.)
        for d in (UP, DOWN, LEFT, RIGHT):
            if (neighbour(ea, d) == eb and link(ea, d) != key
                    and self.used < len(cells) - 1):
                self.set(link(ea, d), False, todo)

    # -----------------------------------------------------------------------
    # 3. The tile rule: each tile has exactly 2 used links.
    #    - 2 already used        -> every other link is unused
    #    - only 2 still possible -> both must be used
    #    Re-check a tile whenever one of its links changes, until nothing new.
    # -----------------------------------------------------------------------
    def propagate(self, todo):
        while todo:
            cell = todo.pop()
            keys = [link(cell, d) for d in (UP, DOWN, LEFT, RIGHT)
                    if link(cell, d) in self.links]
            used = [k for k in keys if self.links[k] is True]
            open_ = [k for k in keys if self.links[k] is None]
            if len(used) > 2 or len(used) + len(open_) < 2:
                raise Contradiction
            if len(used) == 2:
                for k in open_:
                    self.set(k, False, todo)
            elif len(used) + len(open_) == 2:
                for k in open_:
                    self.set(k, True, todo)


def start():
    s = State()
    for c in cells:
        for d in (UP, DOWN, LEFT, RIGHT):
            nj, ni = neighbour(c, d)
            if 0 <= nj < H and 0 <= ni < W and grid[nj][ni] != "#":
                s.links[link(c, d)] = None
    todo = []
    for c in cells:                           # tiles that are already known
        shape = grid[c[0]][c[1]]
        if shape in shape_links:
            for d in (UP, DOWN, LEFT, RIGHT):
                key = link(c, d)
                wanted = d in shape_links[shape]
                if key not in s.links:
                    if wanted:                # points off-board / into '#'
                        raise Contradiction
                    continue
                s.set(key, wanted, todo)
    todo.extend(cells)
    s.propagate(todo)
    return s


# ---------------------------------------------------------------------------
# 4. Only when the rules are stuck: guess ONE link, let the rules run, and
#    if that breaks a rule, the opposite is forced. A wrong guess is
#    usually caught within a few tiles, not thousands of steps later.
# ---------------------------------------------------------------------------
guesses = 0


def solve(s):
    global guesses
    open_ = [k for k, v in s.links.items() if v is None]
    if not open_:
        return s if s.used == len(cells) else None
    # Prefer a link touching a tile that is half done (has 1 used link).
    degree = {c: 0 for c in cells}
    for k, v in s.links.items():
        if v:
            degree[k[0]] += 1
            degree[k[1]] += 1
    key = max(open_, key=lambda k: degree[k[0]] + degree[k[1]])

    for value in (True, False):
        guesses += 1
        trial = s.copy()
        try:
            trial.set(key, value, todo := [])
            trial.propagate(todo)
        except Contradiction:
            continue
        if (done := solve(trial)) is not None:
            return done
    return None


solution = solve(start())
total = 0
for c in cells:
    used = frozenset(d for d in (UP, DOWN, LEFT, RIGHT)
                     if solution.links.get(link(c, d)))
    total += cost[links_shape[used]] * (1 + c[0] + 1000 * c[1])
print(total, f"({guesses} guesses)")
