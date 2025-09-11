


def minWindowSubstring(char,t):
    n = len(char)
    hsh = {}
    count = len(t)
    
    for i in t:
        hsh[i] = hsh.get(i,0)+1
        
    min_len = float('inf')
    i = j = 0
    start_index = 0
    
    while j < n:
        if char[j] in hsh:
            if hsh[char[j]] > 0 :
               count -= 1
            hsh[char[j]] -= 1
        
        while count == 0:
            if j-i+1 < min_len:
                min_len = j-i+1
                start_index = i
                
            if char[i] in hsh:
                hsh[char[i]] += 1
                if hsh[char[i]] > 0:
                    count += 1
            i += 1
        j += 1
    return "" if min_len == float('inf') else char[start_index: start_index+min_len]
        
print(minWindowSubstring("ADOBECODEBANC","ABC"))