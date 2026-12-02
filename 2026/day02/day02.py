from itertools import pairwise
from collections import Counter

COLOR_TO_IDX = {char: val for val, char in enumerate("roygbv")}
INDICES = list(range(1, 7))
DISTANCES = [INDICES[6 - i :] + INDICES[: 6 - i] for i in INDICES]
ORDER = "rvbgyo"

with open("input.txt") as f:
    program = f.read().strip()


def part1(program):
    program = 'r' + program
    return sum(
        DISTANCES[COLOR_TO_IDX[a]][COLOR_TO_IDX[b]]
        for (a, b) in pairwise(program)
    )

def part2(program):
    counts = Counter(program)
    bestprogram = ''.join(char * counts[char] for char in ORDER)
    return part1(bestprogram)


print(part1(program))
print(part2(program))