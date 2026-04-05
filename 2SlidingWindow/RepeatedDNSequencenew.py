


def repeatedDNS(s):
    hsh = {}
    i = 0
    j = 0
    n = len(s)
    maxcount = 0
    while j < n:
        hsh[s[j]] = hsh.get(s[j], 0)+1
        if len(hsh) <= 1:
            maxcount = max(maxcount, j-i+1)
            j += 1
        elif len(hsh) > 1:
            while len(hsh) > 1:
                hsh[s[i]] -= 1
                if hsh[s[i]] == 0:
                    del hsh[s[i]]
                i += 1
            j += 1
    return maxcount          
print(repeatedDNS("AATTCGGG"))                
         
            
        