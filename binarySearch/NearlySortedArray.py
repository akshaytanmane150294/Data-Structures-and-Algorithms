


def nearlySortedArray(arr,ele):
    start = 0
    end = len(arr)-1
    
    while start <= end:
        mid = start+(end-start)//2
        if arr[mid] == ele:
            return mid
        if mid-1 >= start and arr[mid-1] == ele:
            return mid-1
        if mid+1 <= end and arr[mid+1] == ele:
            return mid+1
        elif arr[mid] > ele:
            end = mid-2
        else:
            start = mid+2

print(nearlySortedArray([2, 3, 1, 4],  2))