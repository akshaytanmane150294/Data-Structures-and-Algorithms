def lastOccurance(arr, element):
    start = 0
    end = len(arr)-1
    while start <= end:
        mid = start + (end-start)//2
        
        if element == arr[mid]:
            res = mid
            start = mid+1
        elif element > arr[mid]:
            start = mid+1
        else:
            end = mid-1
    return res

def firstOccurance(arr, element):
    start = 0
    end = len(arr)-1
    while start <= end:
        mid = start + (end-start)//2
        
        if element == arr[mid]:
            res = mid
            end = mid-1
        elif element > arr[mid]:
            start = mid+1
        else:
            end = mid-1
    return res

def FirstandLastOccurance(arr,element):
   print(firstOccurance(arr, element))
   print(lastOccurance(arr, element))
FirstandLastOccurance([2,5,6,7,8,10,10,10,10,14,15,16,18],10)
        