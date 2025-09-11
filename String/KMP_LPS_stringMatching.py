
def longestPrefixSuffix(pattern):
    m = len(pattern)
    length = 0
    lps = [0]*m
    lps[0] = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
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

def knuthMorrisPratt(string,pattern):
    n = len(string)
    m = len(pattern)
    lps = longestPrefixSuffix(pattern)
    i = 0 
    j = 0
    result = []
    while i < n:
        if string[i] == pattern[j]:
            i += 1
            j += 1
        if j == m:    # j ==m 
            result.append(i-j+1) # yha pe j bhi likh skte ho
            j = lps[j-1]
        elif i < n and string[i] != pattern[j]: # i < n edges cases
            if j != 0 :
                j = lps[j-1]
            else:
                i += 1
    return result
print(knuthMorrisPratt("aaaaaaac","aaac"))       
            
            
        