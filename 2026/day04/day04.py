with open("input.txt") as f:
    BARCODES = f.read().split("\n")


def check_period(barcode, indices, n):
    period = [0] * n
    for idx in indices:
        occupied = idx % n
        if period[occupied] == 0 or period[occupied] == barcode[idx]:
            period[occupied] = barcode[idx]
        else:
            return False
    return True


def find_period(barcode):
    barcode = barcode.strip("?")  # re.search(r'^[?]*(.+?)[?]*$', barcode).groups()[0]
    letters = [i for i, c in enumerate(barcode) if c != "?"]
    if len(letters) <= 1:
        return 1
    for n in range(1, len(barcode)):
        if check_period(barcode, letters, n):
            return n
    return len(barcode)


def part1():
    return sum(map(find_period, BARCODES))


def part2():
    return find_period("".join(BARCODES))


print(part1())
print(part2())
