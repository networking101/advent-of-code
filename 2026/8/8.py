Seed = "mjncshkq"
PasswordStart = 1405
PasswordLength = 16

pattern = Seed

index = 0
while len(pattern) < PasswordStart + PasswordLength:
    pattern += pattern[index: index + index + 1][::-1]
    index += 1

print(pattern[PasswordStart-1: PasswordStart-1 + PasswordLength])


newPasswordStart = PasswordStart + 100000000000000

index = 0
regions = []
total_size = len(Seed)
while total_size < newPasswordStart:
    regions.append((index, total_size))

    index += 1
    total_size += index

regions.append((index, total_size))

gold = ""
for i in range(PasswordLength):
    currPos = newPasswordStart - 1 + i

    while currPos > len(Seed):
        oldIndex = 0
        oldTotalSize = 0
        for newIndex, newTotalSize in regions:
            if currPos < newTotalSize:
                break
            index = newIndex
            totalSize = newTotalSize
            
        currPos = (index * 2) - 1 - (currPos - totalSize - 1)

    gold += Seed[currPos % len(Seed)]

print(gold)