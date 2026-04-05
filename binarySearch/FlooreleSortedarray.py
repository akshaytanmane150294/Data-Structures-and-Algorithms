

def floorElementsortedArray(arr,ele):
    start = 0
    end = len(arr)-1
    
    while start <= end:
        mid = start+(end-start)//2
        if arr[mid] ==  ele:
            return arr[mid]
        elif arr[mid] > ele:
            end = mid-1
        elif arr[mid] < ele:
            res = arr[mid]
            start = mid+1
            
    return res
print(floorElementsortedArray([1, 2, 8, 10, 10, 12, 19], 5))