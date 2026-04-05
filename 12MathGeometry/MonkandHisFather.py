



def monkandHisFather(n):
    count = 0
    index = 0
    while n:
        if n & 1 != 0:
            count = index
        n = n >> 1
        index += 1
    return count
print(monkandHisFather(2))