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


def check_loop(grid):
    for r in range(rows):
        vert = 0
        for c in range(cols):
            if grid[(r, c)] in ["|FJL7"]: vert += 1
        if vert % 2 != 0: return False
    
    for c in range(cols):
        horiz = 0
        for r in range(rows):
            if grid[(r, c)] in ["-FJL7"]: horiz += 1
        if horiz % 2 != 0: return False
    return True

def check_loop2(grid):
    to_visit = len([v for v in grid.values() if v != '#'])
    curr_p, d = (0, 0), (0, 1)
    seen = {curr_p}
    while True:
        next_p = curr_p[0] + d[0], curr_p[1] + d[1]
        if next_p in seen:
            #print(len(seen))
            return len(seen) == to_visit
        p = grid[next_p]
        p_enc = list(ENCODE[p])
        incoming_d = DIRECTIONS.index((-d[0], -d[1]))
        if p == "#" or p_enc[incoming_d] != 0:
            return False
        p_enc[incoming_d] = 1
        d = DIRECTIONS[p_enc.index(0)]
        seen.add(next_p)
        curr_p = next_p

def part2(grid):

    def get_areas_to_fill():
        points = next(((r, c) for (r, c), val in g.items() if val == "."))

    # def solve(g):
    #     try:
    #         tofill = next(((r, c) for (r, c), val in g.items() if val == "."))
    #     except StopIteration:
    #         return check_loop2(g), g
    #     candidates = infer(g, *tofill)
    #     if len(candidates) == 0:
    #         return False, None
    #     for pipe in candidates:
    #         new_g = g.copy()
    #         new_g[tofill] = pipe
    #         ok, new_g = solve(new_g)
    #         if ok:
    #             return True, new_g
    #     return False, None

    # return solve(grid)


print(part1(grid))
draw(grid)
print(score(grid))
print("----")
ok, g2 = part2(grid)
print(ok)
if ok:
    draw(g2)
    print(score(g2))
