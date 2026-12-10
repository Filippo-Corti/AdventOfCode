from collections import defaultdict
from heapq import heappush, heappop
from math import prod
from itertools import batched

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

DIRECTIONS = [(-1, 0), (1, 0), (0, 1), (0, -1)]

robots = [p for p, val in grid.items() if val == "@"]
shelters = [p for p, val in grid.items() if val == "S"]

region_rows = {robot_row for robot_row, _ in robots}
regions = {
    row: [(r, s) for r, s in zip(robots, shelters) if r[0] == row]
    for row in region_rows
}

print(robots)
print(shelters)


def neighbours(node):
    r, c = node
    return ((r + dr, c + dc) for dr, dc in DIRECTIONS if grid[(r + dr, c + dc)] != "#")


def shortest_path(start, dest):
    seen = {start}
    frontier = [(0, start)]
    while frontier:
        curr_cost, curr_node = heappop(frontier)
        if curr_node == dest:
            return curr_cost
        for neigh_node in neighbours(curr_node):
            if neigh_node not in seen:
                heappush(frontier, (curr_cost + 1, neigh_node))
                seen.add(neigh_node)
    return -1


def part1():
    return prod(
        sum(shortest_path(robot, shelter) for robot, shelter in region)
        for _, region in regions.items()
    )


print(part1())
