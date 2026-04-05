

def delete(arr,  mid):
    if mid == len(arr):
        arr.pop()
        return 
    val = arr[len(arr)-1]
    arr.pop()
    delete(arr,  mid)
    arr.append(val)
    return arr

def delMidelearr(arr):
    
    mid = len(arr)//2 + 1
    return delete(arr, mid)
print(delMidelearr([1,2,3,4,5]))