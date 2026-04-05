


def NumTimesSortedarray(arr):
    start = 0
    end = len(arr)-1
    res = -1
    while start <= end:
        mid = start + (end-start)//2    
        next = (mid+1)% len(arr)
        prev = (mid+len(arr)-1)%len(arr )
        
        if arr[mid] <= arr[next]  and arr[mid] <= arr[prev]:
            return mid
        elif arr[start] <= arr[mid]:
            start = mid + 1
        elif arr[mid] <= arr[end]:
            end = mid - 1 
     
print(NumTimesSortedarray([11,12,15,16,17,18,5,6,8,10]))