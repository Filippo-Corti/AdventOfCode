from math import sqrt, ceil

with open("input.txt") as f:
    seed = next(f).split(": ")[1].strip()
    password_start = int(next(f).split(": ")[1])
    password_length = int(next(f).split(": ")[1])


def solve_quadratic(a, b, c):
    """Solve ax^2 + bx + c = 0"""
    delta = b * b - 4 * a * c
    return (-b + sqrt(delta)) / (2 * a), (-b - sqrt(delta)) / (2 * a)


def find_letter(i):
    """Find the value of the i-th letter in the password"""
    if i <= len(seed):
        return seed[i - 1]
    x1, x2 = solve_quadratic(1, 1, -2 * (i - len(seed)))
    n = ceil(max(x1, x2))  # i was generated at the n-th step
    rightn = len(seed) + (n * (n + 1)) // 2
    return find_letter(n + rightn - i)


def get_password(start, length):
    return "".join((find_letter(i) for i in range(start, start + length)))


print(get_password(password_start, password_length))
print(get_password(password_start + 100000000000000, password_length))
