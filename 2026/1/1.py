import collections

with open("input", "r") as fp:
    lines = [int(x) for x in [line.strip() for line in fp]]

c = collections.Counter(lines)

sorted_up = dict(sorted(c.items(), key=lambda item: item[1]))
sorted_down = dict(sorted(c.items(), key=lambda item: item[1], reverse=True))

silver = 1
index = 0
for k, v in sorted_down.items():
    silver *= k
    if index == 2:
        print(silver)
    index += 1


gold = 1
index = 0
for k, v in sorted_up.items():
    gold *= k
    if index == 2:
        print(gold)
    index += 1


