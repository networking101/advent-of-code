with open("input", "r") as fp:
    lines = [line.strip() for line in fp]

points = set()
ats = {}
froms = {}
betweens = {}

for line in lines:
    point, description = line.split(" is ")

    if "at" in description:
        ats[point] = [int(x) for x in description[3:].split(",")]


    if "from" in description:
        offset, ref = description.split(" from ")
        offset = [int(x) for x in offset.split(",")]
        froms[point] = (offset, ref)
        points.add(ref)

    if "between" in description:
        first, second = description[8:].split(" and ")
        betweens[point] = (first, second)
        points.add(first)
        points.add(second)
    
    points.add(point)


while "SHOVEL" not in ats:
    for point, (offset, ref) in froms.items():
        if ref in ats:
            ats[point] = ats[ref][0] + offset[0], ats[ref][1] + offset[1]

    for point, (first, second) in betweens.items():
        if first in ats and second in ats:
            x = (ats[first][0] + ats[second][0]) // 2
            y = (ats[first][1] + ats[second][1]) // 2
            ats[point] = (x, y)

print(f"{ats["SHOVEL"][0]},{ats["SHOVEL"][1]}")


# gold

# index = 0
# while len(lines) != len(ats):
#     print(index, len(lines), len(ats))
#     for point, (offset, ref) in froms.items():
#         if ref in ats:
#             ats[point] = ats[ref][0] + offset[0], ats[ref][1] + offset[1]

#         if ref not in ats and point in ats:
#             ats[ref] = ats[point][0] - offset[0], ats[point][1] - offset[1]


#     for point, (first, second) in betweens.items():
#         if first in ats and second in ats:
#             x = (ats[first][0] + ats[second][0]) // 2
#             y = (ats[first][1] + ats[second][1]) // 2
#             ats[point] = (x, y)

#         if point in ats and second in ats:
#             x = ats[point][0] * 2 - ats[second][0]
#             y = ats[point][1] * 2 - ats[second][1]
#             ats[first] = (x, y)

#         if point in ats and first in ats:
#             x = ats[point][0] * 2 - ats[first][0]
#             y = ats[point][1] * 2 - ats[first][1]
#             ats[second] = (x, y)

#     index += 1
#     # input()

old_x_collection = set()
x_collection = set()
x_collection.add("X")

while len(old_x_collection) != len(x_collection):
    old_x_collection = set(x_collection)

    for point, (offset, ref) in froms.items():
        if point in x_collection:
            x_collection.add(ref)
        elif ref in x_collection:
            x_collection.add(point)

    for point, (first, second) in betweens.items():
        if point in x_collection:
            x_collection.add(first)
            x_collection.add(second)
        elif first in x_collection:
            x_collection.add(point)
            x_collection.add(second)
        if second in x_collection:
            x_collection.add(point)
            x_collection.add(first)

print(x_collection)

print("\nFROMS")
for point, (offset, ref) in froms.items():
    if point in x_collection or ref in x_collection:
        print(f"{point}: {offset} , {ref}")

print("\nBETWEENS")
for point, (first, second) in betweens.items():
    if point in x_collection or first in x_collection or second in x_collection:
        print(f"{point}: {(first, second)}")