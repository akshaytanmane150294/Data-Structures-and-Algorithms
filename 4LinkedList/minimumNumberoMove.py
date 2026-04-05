


def minMovemakequal(arr):
    arr.sort()
    mid = len(arr)//2
    if len(arr) % 2 == 0:
        median = (arr[mid] + arr[mid-1])//2
    else:
        median = arr[len(arr)//2]
    count = 0
    
    for val in arr:
        count += abs(val - median)
    return count    
print(minMovemakequal([1,10,2,9]))
   