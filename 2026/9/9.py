from copy import deepcopy

with open("2026/9/input2", "r") as fp:
    grid = [[x for x in line.strip()] for line in fp]

maxy = len(grid)
maxx = len(grid[0])

cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

right_block = ["#", "F", "|", "L"]
left_block = ["#", "|", "J", "7"]
up_block = ["#", "-", "J", "L"]
down_block = ["#", "-", "F", "7"]

left_trace = ["-", "F", "L"]
right_trace = ["-", "7", "J"]
up_trace = ["|", "F", "7"]
down_trace = ["|", "L", "J"]

def check_neighbors(grid, j, i):

    if j == 0 or grid[j-1][i] in up_block:
        if i == 0 or grid[j][i-1] in left_block:
            grid[j][i] = "F"
        elif i == maxx - 1 or grid[j][i+1] in right_block:
            grid[j][i] = "7"
        elif j == maxy - 1 or grid[j+1][i] in down_block:
            grid[j][i] = "-"

    if j == maxy - 1 or grid[j+1][i] in down_block:
        if i == 0 or grid[j][i-1] in left_block:
            grid[j][i] = "L"
        elif i == maxx - 1 or grid[j][i+1] in right_block:
            grid[j][i] = "J"
        elif j == 0 or grid[j-1][i] in up_block:
            grid[j][i] = "-"

    if i == 0 or grid[j][i-1] in left_block:
        if j == 0 or grid[j-1][i] in up_block:
            grid[j][i] = "F"
        elif j == maxy - 1 or grid[j+1][i] in down_block:
            grid[j][i] = "L"
        elif i == maxx - 1 or grid[j][i+1] in right_block:
            grid[j][i] = "|"

    if i == maxx - 1 or grid[j][i+1] in right_block:
        if j == 0 or grid[j-1][i] in up_block:
            grid[j][i] = "7"
        elif j == maxy - 1 or grid[j+1][i] in down_block:
            grid[j][i] = "J"
        elif i == 0 or grid[j][i-1] in left_block:
            grid[j][i] = "|"

    if j != 0 and grid[j-1][i] in up_trace:
        if j != maxy - 1 and grid[j+1][i] in down_trace:
            grid[j][i] = "|"
        elif i != 0 and grid[j][i-1] in left_trace:
            grid[j][i] = "J"
        elif i != maxx - 1 and grid[j][i+1] in right_trace:
            grid[j][i] = "L"

    if j != maxy - 1 and grid[j+1][i] in down_trace:
        if j != 0 and grid[j-1][i] in up_trace:
            grid[j][i] = "|"
        elif i != 0 and grid[j][i-1] in left_trace:
            grid[j][i] = "7"
        elif i != maxx - 1 and grid[j][i+1] in right_trace:
            grid[j][i] = "F"

    if i != 0 and grid[j][i-1] in left_trace:
        if i != maxx - 1 and grid[j][i+1] in right_trace:
            grid[j][i] = "-"
        elif j != 0 and grid[j-1][i] in up_trace:
            grid[j][i] = "J"
        elif j != maxy - 1 and grid[j+1][i] in down_trace:
            grid[j][i] = "7"

    if i != maxx - 1 and grid[j][i+1] in right_trace:
        if i != 0 and grid[j][i-1] in left_trace:
            grid[j][i] = "-"
        elif j != 0 and grid[j-1][i] in up_trace:
            grid[j][i] = "L"
        elif j != maxy - 1 and grid[j+1][i] in down_trace:
            grid[j][i] = "F"

# fill in missing pieces
while True:
    old_grid = deepcopy(grid)
    for j, row in enumerate(grid):
        for i, point in enumerate(row):
            if point != ".":
                continue

            check_neighbors(grid, j, i)

    if old_grid == grid:
        break

# for row in grid:
#     print(row)

silver = 0
for j, row in enumerate(grid):
    for i, point in enumerate(row):
        if point != "." and point != "#":
            silver += (cost[point] * (1 + j + (i * 1000)))

print(silver)
