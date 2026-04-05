
def insertion(arr,temp):
    if len(arr) == 0 or arr[len(arr)-1] <= temp:
        arr.append(temp)
        return
    val = arr[len(arr)-1]
    arr.pop()
    insertion(arr,temp)
    arr.append(val)
    return 
 
def solve(arr):
    if len(arr) == 1:
        return
    temp = arr[len(arr)-1]
    arr.pop()
    solve(arr)
    insertion(arr, temp)
    return arr


def sortanArray(arr):
    return solve(arr)
print(sortanArray([2,3,7,6,4,5,9]))