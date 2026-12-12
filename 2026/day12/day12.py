from itertools import product, combinations
from heapq import heappush, heappop
from collections import defaultdict

DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
SIZE = 19
ENTRIES = [  # Left, Up, Right, Down
    (SIZE // 2, 0),
    (0, SIZE // 2),
    (SIZE // 2, SIZE - 1),
    (SIZE - 1, SIZE // 2),
]
BASE_COSTMAP = {(".", dir1, dir2): 1 for dir1, dir2 in product(DIRECTIONS, repeat=2)}

ROOM_MAPS = dict()

with open("input.txt") as f:
    rooms = f.read().split("Room ")[1:]
    for room in rooms:
        label, recursive, mundane = room.split("\n\n")[:3]
        label = label[1]
        recursive = {
            (r, c): v
            for r, row in enumerate(recursive.split("\n"))
            for c, v in enumerate(row)
        }
        mundane = {
            (r, c): v
            for r, row in enumerate(mundane.split("\n"))
            for c, v in enumerate(row)
        }
        ROOM_MAPS[label] = (recursive, mundane)


def neighbour(map, curr, dir):
    r, c = curr
    dr, dc = dir
    return (r + dr, c + dc) if map.get((r + dr, c + dc), "#") != "#" else None


def invert(dir):
    return -dir[0], -dir[1]


def shortest_path(map, costmap, start, start_dir, end, end_dir):
    seen = {start}
    frontier = [(0, start, start_dir)]
    while frontier:
        cost, curr_node, entry_dir = heappop(frontier)
        for exit_dir in DIRECTIONS:
            if exit_dir == invert(entry_dir):  # Don't go back
                continue
            move_cost = costmap.get((map[curr_node], entry_dir, exit_dir), -1)
            if move_cost == -1:
                continue  # No path through here
            if curr_node == end and exit_dir == end_dir:
                return cost + move_cost
            neigh = neighbour(map, curr_node, exit_dir)
            if not neigh or neigh in seen:
                continue
            seen.add(neigh)
            heappush(frontier, (cost + move_cost, neigh, exit_dir))
    return -1


def get_costmap(lvl):
    if lvl == 0:
        return BASE_COSTMAP
    costmaps = dict()
    prev_costmap = get_costmap(lvl - 1)
    for label in ROOM_MAPS:
        for i, j in product(range(4), repeat=2):
            entry, entry_dir = ENTRIES[i], DIRECTIONS[i]
            exit, exit_dir = ENTRIES[j], DIRECTIONS[j]
            if entry_dir == exit_dir:
                continue
            cost = shortest_path(
                ROOM_MAPS[label][1 if lvl == 1 else 0],
                prev_costmap,
                entry,
                entry_dir,
                exit,
                invert(exit_dir),
            )
            if cost != -1:
                costmaps[(label, entry_dir, invert(exit_dir))] = cost
                costmaps[(label, exit_dir, invert(exit_dir))] = cost
    return costmaps


def find(map_label, lvl):
    costmap = get_costmap(lvl)
    for i, j in product(range(SIZE), repeat=2):
        map = ROOM_MAPS[map_label][1 if lvl == 0 else 0]
        entry, entry_dir = (i, 0), (0, 1)
        exit, exit_dir = (j, SIZE - 1), (0, 1)
        cost = shortest_path(map, costmap, entry, entry_dir, exit, exit_dir)
        if cost != -1:
            return cost


print(find("T", 9))
