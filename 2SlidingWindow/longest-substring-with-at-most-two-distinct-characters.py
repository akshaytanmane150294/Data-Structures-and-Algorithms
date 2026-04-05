def longestsubatmosttwochar(str1):
    n = len(str1)
    j = 0 
    hsh = {}
    k = 2
    i = 0
    maxCount = 0
    while j < n:
        hsh[str1[j]] = hsh.get(str1[j], 0)+1
        if len(hsh) < k:
            j += 1
        elif len(hsh) == k:
            maxCount = max(j-i+1, maxCount)
            j += 1
        elif len(hsh) > k:
            if hsh[str1[i]]:
                hsh[str1[i]] -= 1
                if hsh[str1[i]] == 0:
                    del hsh[str1[i]]
            j += 1
            i += 1
    return maxCount        
    
print(longestsubatmosttwochar("ccaabbb"))