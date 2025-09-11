

def MakeArrayOdd(arr, x):
    n = len(arr)
    res = []
    count1 = 0
    count2 = 0
    for i in arr:
        if i % 2 == 0:
            count1 += 1
        else:
            count2 += 1

    if x % 2 == 0:
        if count2 == 0:
            print(-1)
        elif count2 > 0:
            print(count2)
    else:
        print((count1//2) + (count1 % 2))


print(MakeArrayOdd([2, 3, 4, 17, 9], 2))
