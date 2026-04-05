


def firstandlastOccurance(arr, ele):
    start = 0
    end = len(arr)-1
    firstres = -1 
    
    while start <= end:
        mid = start + (end-start)//2
        if arr[mid] == ele:
            firstres = mid
            end = mid - 1
        elif arr[mid] > ele:
            end = mid - 1
        else:
            start = mid+1
            
    start = 0
    end = len(arr)-1
    lastres = -1  
    while start <= end:
        mid = start + (end-start)//2
        if arr[mid] == ele:
            lastres = mid
            start = mid + 1
        elif arr[mid] > ele:
            end = mid - 1
        else:
            start = mid+1
    return firstres, lastres

print(firstandlastOccurance([2, 4, 10, 10, 10, 18, 20], 10))