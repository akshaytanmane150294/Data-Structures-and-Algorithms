


def profitBurst(arr,k):
    n = len(arr)
    
    maxCount = 0
    sumCount = 0
    i = 0
    j = 0
    
    while j < n:
        sumCount += arr[j]
        if j-i+1 == k:
            maxCount = max(maxCount,sumCount)
            sumCount -= arr[i]
            i += 1
            j += 1
        else:
            j += 1
    return maxCount
print(profitBurst([5,3,7,2,8,4,6],3))