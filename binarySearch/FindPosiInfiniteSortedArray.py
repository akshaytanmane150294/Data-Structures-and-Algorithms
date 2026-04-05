def Binarysearch(arr, start, end , ele):
    
    while start <= end:
        mid = start + (end - start)//2
        
        if arr[mid] == ele:
            return mid
        elif arr[mid] > ele:
            end = mid-1
        else:
            start = mid+1
    return -1

def findPosiinfiniteArray(arr, ele):
    start = 0
    end = 1
    
    while end < len(arr) and arr[end] < ele:
        start = end
        end = end * 2
        
    if end >= len(arr):
        end = len(arr)-1
        
    return Binarysearch(arr, start, end , ele)
print(findPosiinfiniteArray([3, 5, 7, 9, 10, 90, 100, 130, 140, 160, 170], 170))