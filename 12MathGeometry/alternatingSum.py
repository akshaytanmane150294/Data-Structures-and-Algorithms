

def alternateSum(arr):
    n = len(arr)
    l1 = []
    l2 = []
    for i in range(n):
        if i % 2 == 0:
            l1.append(abs(arr[i]))
        else:
            l2.append(abs(arr[i]))
    l1.sort()
    l2.sort(reverse=True)
    if l1[0] < l2[0]:
        l1[0], l2[0] = l2[0], l1[0]
    return sum(l1)-sum(l2)


arr = [-3, -2, -1, 0, 1, 2, 3]
print(alternateSum(arr))
