

def removeElement(arr, val):
    n = len(arr)
    j = 0
    for i in range(n):
        if arr[i] != val:
            arr[j] = arr[i]
            j += 1
    return j,arr[:j]        
print(removeElement([0,1,2,2,3,0,4,2], 2))