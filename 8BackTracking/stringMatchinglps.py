
def lpsstringMatching(s):
    n = len(s)
    lpstable = [0]*n
    pre = 0
    suf = 1
    
    while suf < n:
        if s[pre] == s[suf]:
            lpstable[suf] = pre+1
            suf += 1
            pre += 1
        else:
            if pre == 0:
                lpstable[suf] = 0
                suf += 1
            else:
                pre = lpstable[pre-1]
    return lpstable[len(s)-1] 

print(lpsstringMatching("abcdeabcd"))
    
    
    
