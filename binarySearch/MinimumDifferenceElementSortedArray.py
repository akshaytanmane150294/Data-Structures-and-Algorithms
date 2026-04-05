

def minDiffElementSortedArray(arr, ele):
    start = 0
    end = len(arr)-1
    while start <= end:
        mid = start + (end-start)//2
        if arr[mid] == ele:
            return mid
        elif arr[mid] > ele:
            end =  mid-1
        else:
            start = mid+1
        minValue = min(abs(arr[start] - ele), abs(arr[end] - ele))
    return arr[end]
print(minDiffElementSortedArray([1,3,8,10,15], 12))