def isValid(start, mid, end, k, arr):
    count = 1
    sum = 0
    for i in range(len(arr)):
        sum = sum + arr[i]
        
        if sum > mid:
            count += 1
            sum = arr[i]
            
        if count > k:
            return False
            
    return True


def splitArraylargestsum(arr, k):
    start = max(arr)
    end = sum(arr)
    res = -1
    while start <= end:
        mid = start + (end-start)//2
        if isValid(start, mid, end, k, arr):
            res = mid
            end = mid-1
        else:
            start = mid+1
    return res
print(splitArraylargestsum([7,2,5,10,8], 2))