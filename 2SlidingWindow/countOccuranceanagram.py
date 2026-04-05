


def countOccuranceAnagram(str1, pat):
    n = len(str1)
    k = len(pat)
    hsh = {}
    for i in range(len(pat)):
        hsh[pat[i]] = hsh.get(pat[i], 0)+1
        
    count = len(hsh)
    i = 0
    j = 0
    ans = 0
    while j < n:
        
        if str1[j] in hsh:
            hsh[str1[j]] -= 1
            if hsh[str1[j]] == 0:
                count -= 1
                
        if j - i + 1 < k:
            j += 1
        elif j - i + 1 == k:
            if count == 0:
                ans += 1
                if str1[i] in hsh:
                    if hsh[str1[i]] == 0:
                        count += 1
                    hsh[str1[i]] += 1
            j += 1
            i += 1
    return ans
print(countOccuranceAnagram("forxxorfxdofr", 'for'))
            
            
        