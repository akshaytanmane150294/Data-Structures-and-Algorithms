

def repetitoin(s):
    n = len(s)
    hsh = {}
    count = 0
    maxCount = 0
    j = 0
    i = 0
    while j < n:
        hsh[s[j]] = hsh.get(s[j], 0)+1
        if len(hsh) == j-i+1:
            j += 1
        elif len(hsh) < j-i+1:
            while len(hsh) < j-i+1:
                hsh[s[i]] -= 1
                if hsh[s[i]] == 0:
                    del hsh[s[i]]
                i += 1
            maxCount = max(maxCount,j-i+1)
            j += 1
    return maxCount     
print(repetitoin("ATTCGGGA"))