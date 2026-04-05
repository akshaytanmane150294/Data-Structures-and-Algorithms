
def Longestkuniquechar(arr,k):
    n = len(arr)
    i = 0
    j = 0
    map = {}
    maxCount = 0
    while j < n :
        map[arr[j]] = map.get(arr[j], 0)+1
        if len(map) < k:
            j += 1
        elif len(map) == k:
            maxCount = max(maxCount,j-i+1)
            j += 1
        elif len(map) > k:
            while len(map) > k:
                map[arr[i]] -= 1
                if map[arr[i]] == 0:
                    del map[arr[i]]
                i += 1
            j += 1
    return maxCount

print(Longestkuniquechar('aabacbebebe',3))