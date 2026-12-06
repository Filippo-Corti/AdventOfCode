import re
from functools import reduce
from itertools import product

PATTERNS = [
    (r"\[(\d)\]", lambda m: lambda v: v * 10 + int(m.group(1))),
    (r"\[\*(\d)\]", lambda m: lambda v: v * int(m.group(1))),
    (r"\[/(\d)\]", lambda m: lambda v: v // int(m.group(1))),
    (r"\[(\d)->(\d)\]", lambda m: lambda v: int(f"{v}".replace(m.group(1), m.group(2)))),
    (r"\[oct\]", lambda _: lambda v: int(oct(v)[2:])),
    (r"\[bksp\]", lambda _: lambda v: v // 10),
]

def to_button(label):
    for pattern, build_button in PATTERNS:
        m = re.fullmatch(pattern, label)
        if m is not None:
            return build_button(m)
    assert False, "Unrecognized format"

with open("input.txt") as f:
    buttons = [to_button(label) for label in f.read().split()]

def part1(buttons):
    exec = lambda bs: reduce(lambda v, b: b(v), bs, 0)
    return sum({exec(three_bs) for three_bs in product(buttons + [lambda v: v], repeat=3)})

def part2(buttons):
    seen = {0}
    frontier = [0]
    
    while frontier:
        v = frontier.pop()
        for b in buttons:
            next_v = b(v)
            if 0 <= next_v <= 9999 and next_v not in seen:
                seen.add(next_v)
                frontier.append(next_v)
    return sum(seen)                

print(part1(buttons))
print(part2(buttons))