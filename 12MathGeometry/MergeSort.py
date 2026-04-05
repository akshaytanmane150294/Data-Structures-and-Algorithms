def mergeCombine(arr, start, end, mid):
    i = start 
    j = mid + 1
    out = []
    
    count = 0
    while i <= mid and j <= end:
        if arr[i] <= arr[j]:
            out.append(arr[i])
            i += 1
        else:
            count += mid-i+1 # j -i+1 like window size
            out.append(arr[j])
            j += 1

    while i <= mid:
        out.append(arr[i])
        i += 1
        
    while j <= end:
        out.append(arr[j])
        j += 1

    for idx in range(len(out)):
        arr[idx + start] = out[idx]
    
    return count

def solveMergeSort(arr, start, end):
    res = 0
    if start < end:
        mid = start + (end-start)//2
        
        res += solveMergeSort(arr, start, mid)
        res += solveMergeSort(arr, mid+1, end)
        
        res += mergeCombine(arr, start, end, mid)
    return res


def mergeSort(arr):
    return solveMergeSort(arr, 0, len(arr)-1)

print(mergeSort([8,5,3,4,1,6,2]))
