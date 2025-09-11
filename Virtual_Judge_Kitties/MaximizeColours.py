

for _ in range(int(input())):
    x, y, z = map(int, input().split())

    count = 0
    if x >= 1:
        count += 1
    if y >= 1:
        count += 1
    if z >= 1:
        count+1

    arr = sorted([x-1, y-1, z-1])
    minvalue = arr[0]
    maxvalue = arr[2]
    if minvalue >= 2:
        count += 3
    elif minvalue == 1 and maxvalue >= 2:
        count += 2
    elif arr[1] >= 1:
        count += 1
    print(count)
