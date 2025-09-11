def hIndex(citations):
    n = len(citations)
    # index = 0
    # while n > index and n - index > citations[index]:
    #     index += 1
    # return n - index
    left = 0
    right = n - 1
    while left <= right:
        mid = left + (right-left)//2
        if citations[mid] == n-mid:
            return n - mid
        elif citations[mid] > n-mid:
            right = mid-1
        else:
            left = mid+1


citations = [1, 2, 100]
print(hIndex(citations))
