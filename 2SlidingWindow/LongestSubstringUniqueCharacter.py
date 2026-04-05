



def longestSubUniquechar(arr,k):
    n = len(arr)
    i = 0
    j = 0
    hsh = {}
    maxCount = 0
    
    while j < n:
        hsh[arr[j]] = hsh.get(arr[j],0)+1
        if len(hsh) < k:
            j += 1
        elif len(hsh) == k:
            maxCount = max(maxCount,j-i+1)
            j += 1
        elif len(hsh) > k:
            while len(hsh) > k:
                hsh[arr[i]] -= 1
                if hsh[arr[i]] == 0:
                    del hsh[arr[i]]
                i += 1
            j += 1
    return maxCount
print(longestSubUniquechar("aabacbebebe",3))
            