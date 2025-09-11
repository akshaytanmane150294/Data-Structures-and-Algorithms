
def longestPrefixSuffix(pattern):
    n = len(pattern)
    length = 0
    lps = [0]*n
    lps[0] = 0
    for i in range(1,n):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
        else:
            while length != 0:
                length = lps[length-1]
                if pattern[i] == pattern[length]:
                    length += 1
                    lps[i] = length
                    break
            else:
                lps[i] = 0
    return "".join(pattern[:length])
                
            
print(longestPrefixSuffix("acacaaa"))
                    
                
                