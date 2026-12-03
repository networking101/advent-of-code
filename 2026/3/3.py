import collections

with open("input", "r") as fp:
    grid = [list(x) for x in [line.strip() for line in fp]]

y_max = len(grid)
x_max = len(grid[0])

silver = 0
gold = 0

for j, y in enumerate(grid[:-1]):
    for i, x in enumerate(y[:-1]):
        outer_edge = min(y_max - j, x_max - i)
        for z in range(1, outer_edge):
            if grid[j][i] == "#" and grid[j][i + z] == "#" and grid[j + z][i] == "#" and grid[j + z][i + z] == "#":
                silver += 1

            for zz in range(0, z):
                if grid[j][i + zz] == "#" and grid[j + zz][i + z] == "#" and grid[j + z][i + z - zz] == "#" and grid[j + z - zz][i] == "#":
                    gold += 1

print(silver)
print(gold)