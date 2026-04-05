


def dailvisitor(arr, k):
    n = len(arr)
    
    i = 0
    j = 0
    
    sum = 0
    maxcount = 0
    
    while j < n:
        sum += arr[j]
        if j-i+1 < k:
            j += 1
        elif j-i+1 == k:
            maxcount = max(maxcount, sum)
            sum -= arr[i]
            i += 1
            j += 1
    return maxcount

print(dailvisitor([4,2,1,7,8,1,2,8,1,0], 3))