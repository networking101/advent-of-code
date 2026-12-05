with open("input", "r") as fp:
    lines = [line.strip() for line in fp]

def twod_transpose(barcode, instruction_size):
    output = [[] for _ in range(instruction_size)]

    for i, c in enumerate(barcode):
        output[i % instruction_size].append(c)

    return output

def check_barcode(transpose):
    for group in transpose:
        group_set = set(group)
        if "?" in group_set:
            group_set.remove("?")
        if len(group_set) > 1:
            return False
    return True

silver = 0
for line in lines:
    for i in range(1, len(line) + 1):
        if check_barcode(twod_transpose(line, i)):
            silver += i
            break
print(silver)

gold = 0
line = "".join(lines)
for i in range(1, len(line) + 1):
    if check_barcode(twod_transpose(line, i)):
        gold += i
        break
print(gold)
