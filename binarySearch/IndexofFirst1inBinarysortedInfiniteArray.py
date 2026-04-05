
def FirstOccubinarySearch(arr, start, end, ele):
    
    res = -1
    while start <= end:
        mid = start + (end-start)//2
        if arr[mid] == ele:
            res = mid
            end = mid-1
        elif arr[mid] > ele:
            end = mid-1
        else:
            start = mid+1
    return res
            


def indexofFirstBinarysortedInfinitearray(arr, ele):
    start = 0
    end = 1
    while arr[end] < ele:
        start  = end
        end = end*2
    
    if end >= len(arr):
        end = len(arr)-1
    
    return FirstOccubinarySearch(arr, start, end, ele)
print(indexofFirstBinarysortedInfinitearray([0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1], 1))

