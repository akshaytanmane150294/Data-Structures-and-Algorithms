


def HowmanyTimesRotatedArray(arr):
    
    n = len(arr)
    start = 0
    end = len(arr)-1
    
    while start <= end:
        mid = start + (end-start)//2
        
        next = (mid + 1)% n
        prev = (mid + n-1)% n
        
        if arr[start] <= arr[end]:
            return start
        
        if arr[mid] <= arr[next] and arr[mid] <= arr[prev]:
            return mid
        elif arr[mid] >= arr[start]: # right side sorted
            start = mid + 1
            
        elif arr[mid] <= arr[end]:  # left side sorted
            end = mid - 1
    return 0       
    
print(HowmanyTimesRotatedArray([11,12,15,18,2,5,6,8]))