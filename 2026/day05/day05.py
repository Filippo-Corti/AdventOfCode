import sys, re
from functools import reduce
from itertools import product

sys.setrecursionlimit(100000)


class ButtonAppendA:
    def __init__(self, A):
        self.A = A

    def apply(self, v):
        return v * 10 + self.A

    def reverse(self, v):
        if v % 10 != self.A:
            return []
        return [v // 10]


class ButtonMultiplyA:
    def __init__(self, A):
        self.A = A

    def apply(self, v):
        return v * self.A

    def reverse(self, v):
        if v % self.A != 0:
            return []
        return [v // self.A]


class ButtonDivideA:
    def __init__(self, A):
        self.A = A

    def apply(self, v):
        return v // self.A

    def reverse(self, v):
        return list(range(v * self.A, (v + 1) * self.A))


class ButtonReplaceAB:
    def __init__(self, A, B):
        self.A, self.B = A, B

    def apply(self, v):
        return int(f"{v}".replace(self.A, self.B))

    def reverse(self, v):
        output = str(v)
        predecessors = set()

        digits = output
        choices = [
            (self.A, self.B) if digit == self.B else (digit,) for digit in digits
        ]

        for candidate in product(*choices):
            previous = int("".join(candidate))
            if self.apply(previous) == v:
                predecessors.add(previous)

        return list(predecessors)


class ButtonOct:
    def __init__(self):
        pass

    def apply(self, v):
        return int(oct(v)[2:])

    def reverse(self, v):
        if "8" in f"{v}" or "9" in f"{v}":
            return []
        return [int(f"{v}", 8)]


class ButtonBackspace:
    def __init__(self):
        pass

    def apply(self, v):
        return v // 10

    def reverse(self, v):
        return [int(f"{v}{i}") for i in "0123456789"]


class ButtonNothing:
    def __init__(self):
        pass

    def apply(self, v):
        return v

    def reverse(self, v):
        return [v]


PATTERNS = [
    (r"\[(\d)\]", lambda m: ButtonAppendA(int(m.group(1)))),
    (r"\[\*(\d)\]", lambda m: ButtonMultiplyA(int(m.group(1)))),
    (r"\[/(\d)\]", lambda m: ButtonDivideA(int(m.group(1)))),
    (r"\[(\d)->(\d)\]", lambda m: ButtonReplaceAB(m.group(1), m.group(2))),
    (r"\[oct\]", lambda _: ButtonOct()),
    (r"\[bksp\]", lambda _: ButtonBackspace()),
]


def to_button(label):
    for pattern, build_button in PATTERNS:
        m = re.fullmatch(pattern, label)
        if m is not None:
            return build_button(m)
    assert False, "Unrecognized format"


def flatten_into_set(l):
    return reduce(lambda acc, newl: acc | set(newl), l, set())


with open("input.txt") as f:
    buttons = [to_button(label) for label in f.read().split()]


def part1(buttons):
    exec = lambda bs: reduce(lambda v, b: b.apply(v), bs, 0)

    return sum(
        {exec(three_bs) for three_bs in product(buttons + [ButtonNothing()], repeat=3)}
    )


def part2(buttons):
    obtainable = {0}

    def is_obtainable(v, history):
        nonlocal obtainable
        if v >= 10000 or v in history:
            return False
        if v in obtainable:
            return True
        prev_vs = flatten_into_set([b.reverse(v) for b in buttons])
        next_history = history + [v]
        for prev_v in prev_vs:
            if is_obtainable(prev_v, next_history):
                obtainable.add(v)
                return True
        return False

    # print(flatten_into_set([b.reverse(9) for b in buttons]))
    return sum(v for v in range(10000) if is_obtainable(v, []))


print(part1(buttons))
print(part2(buttons))
