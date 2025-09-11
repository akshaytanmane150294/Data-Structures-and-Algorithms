def kSmallestElements(arr, k):
    heap = []
    n = len(arr)
    for i in range(k):
        heap.append(arr[i])

    lst = sorted(heap)
    lst.reverse()
    for j in range(k, n):
        if arr[j] < lst[0]:
            lst.pop(0)
            lst.append(arr[j])
            lst.sort()
            lst.reverse()
    return lst

print(kSmallestElements([8, 3, 10, 4, 11, 2, 7, 6, 14, 1], 3))
