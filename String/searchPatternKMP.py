
def lpsfind(pat):
    n = len(pat)
    lps = [0]*n
    lps[0] = 0
    length = 0
    i = 1
    while i < n:
        if pat[i] == pat[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length-1]
            else:
                lps[i] = 0
                i += 1
    return lps
    
def search(pat, txt):
        
    # code here
    lps = lpsfind(pat)
    i = 0
    j = 0
    m = len(pat)
    result = []
    n = len(txt)
    while i < n:
        if txt[i] == pat[j]:
            i += 1
            j += 1
            
        if j == m: # len of pat m
            result.append(i-j)
            j = lps[j-1]
        elif i < n and txt[i] != pat[j]:
            if j != 0:
                j = lps[j-1]
            else:
                i += 1
    return result
print(search("geek","geeksforgeeks"))             
                
            
        
        