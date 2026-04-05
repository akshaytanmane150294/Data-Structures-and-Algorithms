

def longestSubstring(str1,k):
    n = len(str1)
    maxChar = len(set(str1))
    maxCount = 0
    for uniquecount in range(1, maxChar+1):
        hsh = {}
        i = 0
        j = 0
        while j < n:
            hsh[str1[j]] = hsh.get(str1[j], 0)+1
            if len(hsh) < uniquecount:
                j += 1
            elif len(hsh) == uniquecount:
                count = 0
                for val in hsh.values():
                    if val >= k:
                        count += 1
                if count == uniquecount:
                    maxCount = max(maxCount,j-i+1)
                j += 1
            elif len(hsh) > uniquecount:
                while len(hsh) > uniquecount:
                    hsh[str1[i]] -= 1
                    if hsh[str1[i]] == 0:
                        del hsh[str1[i]]
                    i += 1
                j += 1    
    return maxCount
                
# print(longestSubstring("ababacb", 3))
print(longestSubstring("ababbc", 2))
    