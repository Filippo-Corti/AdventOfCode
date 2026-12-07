import re
import numpy as np

with open("input.txt") as f:
    lines = f.read()
    
nodes = sorted(set(re.findall(r"[A-Z]+", lines)))
equations = len(lines.split("\n")) * 2 
idxs = {label: (2 * i, 2 * i + 1) for i, label in enumerate(nodes)}
unknowns = len(nodes) * 2

M = [[0] * unknowns for _ in range(equations)]
b = [0] * equations

for i, line in enumerate(lines.strip().split("\n")):
    xline, yline = 2*i, 2*i+1
    if m := re.fullmatch(r"^(\w+) is at (\d+),(\d+)$", line): # A is at x,y
        ix, iy = idxs[m.group(1)]
        x, y = int(m.group(2)), int(m.group(3))
        M[xline][ix], b[xline] = 1, x # A.x = x
        M[yline][iy], b[yline] = 1, y # A.y = y
    elif m := re.fullmatch(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$", line): # A is dx,dy from B
        ix, iy = idxs[m.group(1)]
        dx, dy = int(m.group(2)), int(m.group(3))
        jx, jy = idxs[m.group(4)]
        M[xline][ix], M[xline][jx], b[xline] = 1, -1, dx # A.x - B.x = dx
        M[yline][iy], M[yline][jy], b[yline] = 1, -1, dy # A.y - B.y = dy
    elif m := re.fullmatch(r"^(\w+) is between (\w+) and (\w+)$", line): # A is between B and C
        ix, iy = idxs[m.group(1)]
        jx, jy = idxs[m.group(2)]
        kx, ky = idxs[m.group(3)]
        M[xline][ix], M[xline][jx], M[xline][kx] = 1, -0.5, -0.5 # A.x - (B.x)/2 - (C.x)/2 = 0
        M[yline][iy], M[yline][jy], M[yline][ky] = 1, -0.5, -0.5 # A.y - (B.y)/2 - (C.y)/2 = 0
        
# Solve Mu = b
u = np.linalg.lstsq(np.array(M), np.array(b), rcond=None)[0]

def part1():
    solx, soly = idxs["SHOVEL"]
    return round(u[solx]), round(u[soly])

def part2():
    solx, soly = idxs["X"]
    return round(u[solx]), round(u[soly])


print(part1())
print(part2())