import itertools
from copy import deepcopy

with open("input", "r") as fp:
    line = fp.read()

buttons = line.replace("[", "").replace("]", "").split()

def get_new_res(b, res):
    new_res = -1
    if b[0] == "*":
        new_res = res * int(b[1:])
    elif b[0] == "/":
        new_res = int(res / int(b[1:]))
    elif "->" in b:
        x, y = b.split("->")
        tmp = str(res)
        tmp = tmp.replace(x, y)
        new_res = int(tmp)
    elif b == "oct":
        tmp = oct(res)
        tmp = str(tmp)[2:]
        new_res = int(tmp)
    elif b == "bksp":
        new_res = res // 10
    else:
        new_res = res * 10 + int(b)
    return new_res

silver = set()
queue = [([], 0, 0)]

while queue:
    pushed, steps, res = queue.pop(0)

    if res in silver or steps > 3:
        continue
    silver.add(res)

    for b in buttons:
        new_res = get_new_res(b, res)

        new_pushed = deepcopy(pushed)
        new_pushed.append(b)
        queue.append((new_pushed, steps + 1, new_res))

print(sum(silver))

gold = set()
queue = [([], 0, 0)]

while queue:
    pushed, steps, res = queue.pop(0)

    if res in gold or res > 9999:
        continue
    gold.add(res)

    for b in buttons:
        new_res = get_new_res(b, res)

        new_pushed = deepcopy(pushed)
        new_pushed.append(b)
        queue.append((new_pushed, steps + 1, new_res))

print(sum(gold))