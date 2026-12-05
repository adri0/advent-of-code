# start from first coord
# go from left to right, top down.
# when finding a tree:
# - goes down, finding each tree below.
#   - for each found tree below:
#       - assume it's a square side, get it's length
#       - verify if remaining corners to form square contain trees.
#       - if all corners contain trees, increase counter

with open("input.txt") as f:
    grid: list[str] = [line.strip() for line in f]

count = 0

# Check each coord
for j in range(len(grid)):
    for i in range(len(grid[j])):
        # if tree found...
        if grid[j][i] == "#":
            # Look on all squares below
            for t in range(j + 1, len(grid)):
                # if tree found...
                if grid[t][i] == "#":
                    # assume square
                    sq_len = t - j

                    # check corners of potential square
                    if (
                        i + sq_len < len(grid)
                        and grid[j][i + sq_len] == "#"
                        and grid[t][i + sq_len] == "#"
                    ):
                        count += 1

print(count)
