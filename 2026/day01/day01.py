from collections import Counter

with open('input.txt') as f:
    lines = [int(x) for x in f.read().split("\n")]
line_counts = Counter(lines).most_common() 

def part1():
    a, b, c = line_counts[:3]
    return a[0] * b[0] * c[0]

def part2():
    a, b, c = line_counts[:-4:-1]  
    return a[0] * b[0] * c[0]

print(part1())
print(part2())