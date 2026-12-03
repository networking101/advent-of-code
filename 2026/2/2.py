import collections

with open("input", "r") as fp:
    line = fp.read()

waypoints = "roygbvroygbvr"

silver = 0

index = 0
for ch in line:
    next_point = waypoints[index+1:].find(ch) + 1

    assert next_point < len(waypoints)

    silver += next_point
    index = (index + next_point) % 6

print(silver)

collect = collections.Counter(line.rstrip())

gold = 6

for k, v in collect.items():
    gold += (v - 1) * 6
gold += 5 * (len(collect) - 1) - (6 - len(collect))

print(gold)


# 5761