

def nextaphabeticElement(arr, ele):
    start = 0
    end = len(arr)-1
    n = len(arr)
    if(ele >= arr[n-1]):
       return arr[0]
    while start <= end:
        mid = start+(end-start)//2
        
        if arr[mid] == ele:
            start = mid+1
        elif arr[mid] > ele:
            res = arr[mid]
            end = mid-1
        elif arr[mid] < ele:
            start = mid+1
            
    return res
print(nextaphabeticElement(["a","b","c","e"],"d"))