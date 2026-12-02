from collections import Counter
from math import prod

with open("input.txt") as f:
    ids = map(int, f.read().split())
    counter = Counter(ids)
    top3 = counter.most_common(3)
    print(prod(n for n, _ in top3))
