def maximumGap(arr) -> int:
    n = len(arr)
    if len(arr) < 2:
        return 0
    
    maxcount = 0
    for i in range(1, n):
        if arr[i-1] < arr[i]:
            diff = arr[i] - arr[i-1]
            maxcount = max(diff,maxcount)
            
    return maxcount
print(maximumGap([3,6,9,1]))



