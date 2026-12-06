from collections import defaultdict
from itertools import pairwise

with open("input.txt") as f:
    adjacencies = defaultdict(set)
    for row in f:
        v, neighs = row.strip().split("-")
        neighs = neighs.split(",")
        for n in neighs:
            adjacencies[v].add(n)
            adjacencies[n].add(v)


def print_grid(grid):
    sep = "\n  " + "     ".join("|" * len(grid[0])) + "\n"
    string_rows = ["--".join((f"{n:04d}" for n in row)) for row in grid]
    print(sep.join(string_rows))


def get_rings(adjacencies):
    steps = list()
    nodes = set(adjacencies.keys())
    removed = set()
    while len(nodes) - len(removed) > 1:
        steps.append(nodes - removed)
        removed |= {n for n in nodes if len(adjacencies[n] - removed) < 4}
    steps.extend([nodes - removed, set()])
    rings = [a - b for a, b in pairwise(steps)]
    return rings


def get_ring_indices(size, i):
    start = size // 2 - i
    ring_size = 2 * i + 1
    end = start + ring_size - 1
    indices = list()
    for i in range(ring_size):
        indices.append((start, start + i))
    for i in range(ring_size - 1):
        indices.append((start + i + 1, end))
    for i in range(ring_size - 1):
        indices.append((end, end - i - 1))
    for i in range(ring_size - 2):
        indices.append((end - i - 1, start))
    return indices


def order_ring(ring):
    start = next(iter(ring))
    n1, n2 = adjacencies[start] & ring
    order = [n1, start, n2]
    next_n = adjacencies[order[-1]] & ring - set(order)
    while next_n:
        order.append(next(iter(next_n)))
        next_n = adjacencies[order[-1]] & ring - set(order)
    return order


rings = get_rings(adjacencies)
size = len(rings[0]) // 4 + 1
grid = [[0] * size for _ in range(size)]
center = rings[-1].pop()
print(f"Center: {center}")
grid[size // 2][size // 2] = int(center)

for i, ring in enumerate(reversed(rings[:-1])):
    order = order_ring(ring)
    ring_indices = get_ring_indices(size, i + 1)
    hook = grid[size // 2 - i][size // 2]
    first_order_idx = order.index(list(adjacencies[str(hook)] & ring)[0])
    first_indices_idx = ring_indices.index((size // 2 - i - 1, size // 2))
    for idx, v in zip(
        ring_indices[first_indices_idx:] + ring_indices[:first_indices_idx],
        order[first_order_idx:] + order[:first_order_idx],
    ):
        if int(v) < 4 or int(v) == 2026:
            print(f"Value {v} in {idx}")
        grid[idx[0]][idx[1]] = int(v)

print_grid(grid)
