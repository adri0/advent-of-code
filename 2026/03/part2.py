# Collect coordinates of all trees
# For all possible pairs of coordinates:
# - Assume they're diagonally opposite coordinates of a square
# - Check if the remaining square corners contain trees.
# - If yes, increase counter.
# Since we'll be counting twice each square, return half of counter

from itertools import combinations

with open("input.txt") as f:
    grid: list[str] = [line.strip() for line in f]

count = 0

# Collect coordinates of all trees
trees = []
for j in range(len(grid)):
    for i in range(len(grid[j])):
        if grid[j][i] == "#":
            trees.append((i, j))


def peek_grid(i: int, j: int) -> str:
    return grid[j][i] if 0 <= i < len(grid) and 0 <= j < len(grid) else "."


for (i1, j1), (i2, j2) in combinations(trees, 2):
    i_delta = i2 - i1
    j_delta = j2 - j1

    # horizontal step to square corner
    if (j_delta + i_delta) % 2 != 0:
        continue
    k = (j_delta + i_delta) // 2

    # vertical step to square corner
    if (j_delta - i_delta) % 2 != 0:
        continue
    p = (j_delta - i_delta) // 2

    if peek_grid(i2 - k, j2 - p) == "#" and peek_grid(i1 + k, j1 + p) == "#":
        count += 1


print(count // 2)
