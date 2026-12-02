from collections import Counter
from math import prod

with open("input.txt") as f:
    ids = map(int, f.read().split())
    counter = Counter(ids)
    least3 = sorted(counter.items(), key=lambda v: v[1])[:3]
    print(prod(n for n, _ in least3))
