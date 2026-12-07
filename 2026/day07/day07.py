import re
from dataclasses import dataclass
from collections import defaultdict

@dataclass
class Location:
    x: int
    y: int


@dataclass
class LocationFrom:
    dx: int
    dy: int
    label: str


@dataclass
class LocationBetween:
    left: str
    right: str


LINE_FORMATS = [
    (
        r"^(\w+) is at (\d+),(\d+)$",
        lambda m: (m.group(1), Location(int(m.group(2)), int(m.group(3)))),
    ),
    (
        r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$",
        lambda m: (
            m.group(1),
            LocationFrom(int(m.group(2)), int(m.group(3)), m.group(4)),
        ),
    ),
    (
        r"^(\w+) is between (\w+) and (\w+)$",
        lambda m: (m.group(1), LocationBetween(m.group(2), m.group(3))),
    ),
]


def parse_row(row):
    for format, build_instruction in LINE_FORMATS:
        m = re.fullmatch(format, row)
        if m is not None:
            return build_instruction(m)
    assert False, "Unrecognized instruction format"


with open("input.txt") as f:
    instructions = dict()
    for row in f:
        label, location = parse_row(row.strip())
        instructions[label] = location

def locate(label):
    instr = instructions[label]
    if isinstance(instr, Location):
        return instr.x, instr.y
    elif isinstance(instr, LocationFrom):
        other = locate(instr.label)
        return instr.dx + other[0], instr.dy + other[1]
    elif isinstance(instr, LocationBetween):
        left = locate(instr.left)
        right = locate(instr.right)
        return (left[0] + right[0]) // 2, (left[1] + right[1]) // 2

def part1():
    return locate("SHOVEL")

def part2():
    return locate("JQ")

print(part1())
print(part2())