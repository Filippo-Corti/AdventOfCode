from collections import defaultdict
from heapq import heappush, heappop
from math import prod
from itertools import batched
from functools import lru_cache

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


def move(node, dir):
    (r, c), (dr, dc) = node, dir
    if grid[(r + dr, c + dc)] != "#":
        return r + dr, c + dc
    return r, c


def neighbours(node):
    return (move(node, dir) for dir in DIRECTIONS)


def multi_neighbours(nodes):
    neighss = [neighbours(node) for node in nodes]
    return zip(*neighss)


def future_cost(s1, s2):
    return (s2[0] - s1[0]) + (s2[1] - s1[1])


def future_multicost(s1s, s2s):
    costs = [shortest_path(s1, s2) for s1, s2 in zip(s1s, s2s)]
    return max(costs)


@lru_cache
def shortest_path(start, dest):
    seen = {start}
    frontier = [(future_cost(start, dest), 0, start)]
    while frontier:
        _, curr_cost, curr_node = heappop(frontier)
        if curr_node == dest:
            return curr_cost
        for neigh_node in neighbours(curr_node):
            if neigh_node not in seen:
                heappush(
                    frontier,
                    (
                        curr_cost + 1 + future_cost(neigh_node, dest),
                        curr_cost + 1,
                        neigh_node,
                    ),
                )
                seen.add(neigh_node)
    return -1


def shortest_multipath(starts, dests):
    starts, dests = tuple(starts), tuple(dests)
    seen = {starts}
    frontier = [(future_multicost(starts, dests), 0, starts)]
    while frontier:
        _, curr_cost, curr_node = heappop(frontier)
        if curr_node == dests:
            return curr_cost
        for neigh_node in multi_neighbours(curr_node):
            if neigh_node not in seen:
                heappush(
                    frontier,
                    (
                        curr_cost + 1 + future_multicost(neigh_node, dests),
                        curr_cost + 1,
                        neigh_node,
                    ),
                )
                seen.add(neigh_node)
    return -1


def part1():
    return prod(
        sum(shortest_path(robot, shelter) for robot, shelter in region)
        for _, region in regions.items()
    )


def part2():
    tot = 1
    for _, region in regions.items():
        robots = tuple(r for r, s in region)
        shelters = tuple(s for r, s in region)
        tot *= shortest_multipath(robots, shelters)
    return tot


print(part1())
print(part2())
