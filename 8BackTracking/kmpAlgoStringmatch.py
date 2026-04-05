
def findlps(lps, s2):
    suff = 1
    pref = 0
    while suff < len(s2):
        if s2[suff] == s2[pref]:
            suff += 1
            pref += 1
        else:
            if pref == 0:
                lps[suff] = 0
                suff += 1
            else:
                prev = lps[prev-1]
    return lps[len(s2)-1]
                
    
def kmpalgoStringmatch(s1, s2):
    n = len(s1)
    m = len(s2)
    lps = [0]* m
    
    findlps(lps, s2)
    
    suff = 0
    pref = 0
    
    while suff < n and pref < m:
        if s1[suff] ==  s2[pref]:
            suff += 1
            pref += 1
        else:
            if pref == 0:
                suff += 1
            else:
                pref = lps[pref-1]
                
    if pref == len(s2):
        return suff - pref
    return -1
print(kmpalgoStringmatch("abcabdefg", "def"))  
        
    
