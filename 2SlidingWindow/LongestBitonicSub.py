from bisect import bisect_left 

def LIS(arr):
    n = len(arr)
    sortedlist = []
    lis = [0]*n
    for i in range(n):
        idx = bisect_left(sortedlist,arr[i])
        if idx == len(sortedlist):
            sortedlist.append(arr[i])
        else:
            sortedlist[idx] = arr[i]
        lis[i] = idx +1
    return lis

def LDS(arr):
    m = len(arr)
    sortedlist2 = []
    lds = [0]*m
    for j in range(m-1,-1,-1):
        idx1 = bisect_left(sortedlist2, arr[j])
        if idx1 == len(sortedlist2):
            sortedlist2.append(arr[j])
        else:
            sortedlist2[idx1] = arr[j]
        lds[j] = idx1 + 1
    return lds

def logestBitsonicSub(arr):
    lisarr = LIS(arr)
    ldsarr = LDS(arr) 
    maxCount = 0
    n = len(arr)
    for i in range(len(arr)):
        if lisarr[i]>1 and ldsarr[i]>1: # Question condition 
            maxCount = max(maxCount, lisarr[i]+ldsarr[i]-1)
    return n-maxCount # Question condition 
print(logestBitsonicSub([1,3,1]))