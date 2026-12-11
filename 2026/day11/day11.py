import re
from itertools import chain
from functools import reduce
from dataclasses import dataclass
from math import inf
from collections import Counter, defaultdict


@dataclass
class Sum:
    v: int

    def exec(self, x):
        return x + self.v

    def exec_interval(self, a, b):
        l, r = self.exec(a), self.exec(b)
        return [(min(l, r), max(l, r))]


@dataclass
class Sub:
    v: int

    def exec(self, x):
        return self.v - x

    def exec_interval(self, a, b):
        l, r = self.exec(a), self.exec(b)
        return [(min(l, r), max(l, r))]


@dataclass
class If:
    symb: str
    v: int
    instr: Sum | Sub

    def exec(self, x):
        if self.symb == ">":
            return self.instr.exec(x) if x > self.v else x
        elif self.symb == "<":
            return self.instr.exec(x) if x < self.v else x

    def exec_interval(self, a, b):
        if self.symb == ">" and b <= self.v:
            return [(a, b)]
        if self.symb == "<" and a >= self.v:
            return [(a, b)]
        if self.symb == ">" and a > self.v:
            return [self.instr.exec_interval(a, b)[0]]
        if self.symb == "<" and b < self.v:
            return [self.instr.exec_interval(a, b)[0]]
        i1 = (a, self.v) if self.symb == ">" else (a, self.v - 1)
        i2 = (self.v + 1, b) if self.symb == ">" else (self.v, b)
        return [self.exec_interval(*i1)[0], self.exec_interval(*i2)[0]]


program = list()
with open("input.txt") as f:
    for line in f:
        line = line.strip().split(" if ")
        if m := re.fullmatch(r"^acc = acc \+ ([-]?\d+)$", line[0]):
            instr = Sum(int(m.group(1)))
        elif m := re.fullmatch(r"^acc = ([-]?\d+) - acc$", line[0]):
            instr = Sub(int(m.group(1)))
        if len(line) > 1:
            m = re.fullmatch(r"acc (.) ([-]?\d+)", line[1])
            symb, val = m.groups()
            instr = If(symb, int(val), instr)
        program.append(instr)


def part1(program):
    return reduce(lambda x, i: i.exec(x), program, 2026)


def part2(program):
    intervals = {(-inf, +inf): 1}
    for j, line in enumerate(program):
        new_intervals = defaultdict(int)
        for (a, b), count in intervals.items():
            new_is = line.exec_interval(a, b)
            for x, y in new_is:
                new_intervals[(x, y)] += count
        intervals = new_intervals
    return sum(count for (a, b), count in intervals.items() if a <= 2026 <= b)


print(part1(program))
print(part2(program))
