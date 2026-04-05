

from collections import deque
def minSumSubarray(arr, k):
    n = len(arr)
    i = 0
    j = 0
    
    minCount = float('inf')
    sum = 0
    while j < n:
        sum += arr[j]
        if sum > k:
            while sum > k:
                sum -= arr[i]
                i += 1
            
        if sum == k:
            minCount = min(minCount, j-i+1)
        j += 1
            
    return minCount   
print(minSumSubarray([2,3,-1,2,-4,3], 5))
            
            