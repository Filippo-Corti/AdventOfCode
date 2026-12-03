from itertools import combinations

with open("input.txt") as f:
    LINES = f.readlines()
    MAP = [
        (r, c)
        for r, line in enumerate(LINES)
        for c, char in enumerate(line)
        if char == "#"
    ]
    MAPSET = set(MAP)


def are_square(p1, p2):
    r1, c1 = p1
    r2, c2 = p2
    dr, dc = r2 - r1, c2 - c1
    return (r1 + dc, c1 - dr) in MAPSET and (r2 + dc, c2 - dr) in MAPSET


def part1():
    candidates = list()
    for r, line in enumerate(LINES):
        trees = [i for i, c in enumerate(line) if c == "#"]
        candidates.extend([((r, c[0]), (r, c[1])) for c in combinations(trees, 2)])
    return len(list(filter(lambda c: are_square(*c), candidates)))


def part2():
    candidates = list(combinations(MAP, 2))
    return len(list(filter(lambda c: are_square(*c), candidates))) // 2


print(part1())
print(part2())
