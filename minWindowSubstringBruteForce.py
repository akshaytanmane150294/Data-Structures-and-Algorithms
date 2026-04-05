

from collections import Counter

def minWindowSubstring(text,pat):
    n = len(text)
    m = len(pat)
    hsh = Counter(pat)
    
    minLen = float('inf')
    minWindow = 0
    for i in range(n):
        hshmap = hsh.copy()
        for j in range(i,n):
            
            if text[j] in hshmap:
                hshmap[text[j]] -= 1
                if hshmap[text[j]] == 0:
                    del hshmap[text[j]]
            
            if not hshmap:
                if (j-i+1) < minLen:
                    minLen = j-i+1
                    minWindow = text[i:j+1]
                break
    return minWindow
                
# print(minWindowSubstring("ADOBECODEBANC","ABC"))
                        
                        
def minWindowSubstringoptimize(s,t):
    n = len(s)
    
    minlen = float('inf')
    i = 0
    j = 0
    hsh = Counter(t)
    count = len(t)
    minwindow = ''
    
    while j < n:
        if s[j] in hsh:
            if hsh[s[j]] > 0:
                count -= 1
            hsh[s[j]] -= 1
            
        while count == 0:
            if j-i+1 < minlen:
                minlen = j-i+1
                minwindow = s[i:j+1]
            if s[i] in hsh:
                hsh[s[i]] += 1
                if hsh[s[i]] > 0:
                    count += 1
            i += 1
        j += 1
    return minwindow
print(minWindowSubstringoptimize("ADOBECODEBANC","ABC"))