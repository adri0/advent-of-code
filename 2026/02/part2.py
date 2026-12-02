COLOURS = "roygbv"
POS = {c: pos for pos, c in enumerate(COLOURS)}


with open("input.txt") as f:
    input = map(POS.get, f.read())
    input = sorted(input, key=lambda v: -v if v > 0 else -6)

traveled = 0
prev = 0

for cur in input:
    if cur - prev > 0:
        traveled += cur - prev
    else:
        traveled += 6 - prev + cur
    prev = cur

print(traveled)
