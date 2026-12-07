import re
from z3 import Real, Solver

with open("input.txt") as f:
    lines = f.read()
    
nodes = sorted(set(re.findall(r"[A-Z]+", lines)))
idxs = {label: (Real(f"{label}_x"), Real(f"{label}_y")) for label in nodes}
solver = Solver()

for i, line in enumerate(lines.strip().split("\n")):
    xline, yline = 2*i, 2*i+1
    if m := re.fullmatch(r"^(\w+) is at (\d+),(\d+)$", line): # A is at x,y
        ix, iy = idxs[m.group(1)]
        x, y = int(m.group(2)), int(m.group(3))
        solver.add(ix == x, iy == y) 
    elif m := re.fullmatch(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$", line): # A is dx,dy from B
        ix, iy = idxs[m.group(1)]
        dx, dy = int(m.group(2)), int(m.group(3))
        jx, jy = idxs[m.group(4)]
        solver.add(ix - jx == dx, iy - jy == dy) 
    elif m := re.fullmatch(r"^(\w+) is between (\w+) and (\w+)$", line): # A is between B and C
        ix, iy = idxs[m.group(1)]
        jx, jy = idxs[m.group(2)]
        kx, ky = idxs[m.group(3)]
        solver.add(ix == (jx + kx) / 2, iy == (jy + ky) / 2)
        
# Solve using Z3
solver.check()
model = solver.model()
def part1():
    solx, soly = idxs["SHOVEL"]
    x = model.eval(solx, model_completion=True).as_fraction()
    y = model.eval(soly, model_completion=True).as_fraction()
    return round(x), round(y)

def part2():
    solx, soly = idxs["X"]
    x = model.eval(solx, model_completion=True).as_fraction()
    y = model.eval(soly, model_completion=True).as_fraction()
    return round(x), round(y)


print(part1())
print(part2())