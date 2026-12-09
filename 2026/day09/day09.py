import sys
from itertools import product
from collections import defaultdict

sys.setrecursionlimit(100000)

with open("input.txt") as f:
    lines = f.readlines()
    grid = defaultdict(
        lambda: "#",
        {
            (r, c): val
            for (r, row) in enumerate(lines)
            for (c, val) in enumerate(row.strip())
        },
    )
    rows = len(lines)
    cols = len(lines[0].strip())

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

ENCODE = {
    "|": (0, 1, 0, 1),
    "-": (1, 0, 1, 0),
    "L": (0, 0, 1, 1),
    "J": (0, 1, 1, 0),
    "F": (1, 0, 0, 1),
    "7": (1, 1, 0, 0),
    "#": (1, 1, 1, 1),
    ".": (0, 0, 0, 0),
}
DECODE = {v: k for k, v in ENCODE.items()}
PIPE_NAMES = set(ENCODE.keys())

TIME_TO_PRINT = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def draw(grid):
    for r in range(rows):
        print("".join(grid[(r, c)] for c in range(cols)))


def score(grid):
    total = 0
    for (r, c), val in grid.items():
        total += TIME_TO_PRINT.get(val, 0) * (1 + r + 1000 * c)
    return total


def compatible_encoding(partial_enc):
    compatibles = set()
    for p, enc in ENCODE.items():
        if all((partial_enc[i] == "?" or enc[i] == partial_enc[i] for i in range(4))):
            compatibles.add(p)
    return compatibles - set(".#")


def infer(grid, r, c):
    partial_encoding = list()
    for d, (dr, dc) in enumerate(DIRECTIONS):
        invd = (d + 2) % 4
        neigh = grid[(r + dr, c + dc)]
        partial_encoding.append(ENCODE[neigh][invd] if neigh != "." else "?")
    pipes = compatible_encoding(partial_encoding)
    return list(pipes)


def part1(grid):

    def fillup(grid):
        additions = False
        for r, c in product(range(rows), range(cols)):
            if grid[(r, c)] != ".":
                continue
            pipes = infer(grid, r, c)
            if len(pipes) == 1:
                grid[(r, c)] = pipes[0]
                additions = True
        return additions

    filled = True
    while filled:
        filled = fillup(grid)


def check_loop(grid, start=(0, 0)):
    curr_p, d = start, next(
        (DIRECTIONS[i] for i in range(4) if ENCODE[grid[start]][i] == 0)
    )
    seen = {curr_p}
    while True:
        next_p = curr_p[0] + d[0], curr_p[1] + d[1]
        if next_p in seen:
            # print(f"Result is TRUE")
            return True, len(seen)
        p = grid[next_p]
        p_enc = list(ENCODE[p])
        incoming_d = DIRECTIONS.index((-d[0], -d[1]))
        if p in ".#" or p_enc[incoming_d] != 0:
            # print(f"Result is FALSE")
            return False, len(seen)
        p_enc[incoming_d] = 1
        d = DIRECTIONS[p_enc.index(0)]
        seen.add(next_p)
        curr_p = next_p


def part2(grid):
    to_visit = len([v for v in grid.values() if v != "#"])

    def solve(g):
        try:
            tofill = next(((r, c) for (r, c), val in g.items() if val == "."))
        except StopIteration:
            loop, seen = check_loop(g)
            return loop and seen == to_visit, g
        candidates = infer(g, *tofill)
        if len(candidates) == 0:
            return False, None
        for pipe in candidates:
            new_g = g.copy()
            new_g[tofill] = pipe
            loop, seen = check_loop(new_g, tofill)  # Check if this adds an early loop
            if loop and seen == to_visit:
                return True, new_g
            if loop and seen < to_visit:  # Do not even try if it loops early
                continue
            ok, new_g = solve(new_g)
            if ok:
                return True, new_g
        return False, None

    return solve(grid)


part1(grid)
print(score(grid))
ok, g2 = part2(grid)
print(score(g2))
