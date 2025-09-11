

def permutationInString(s1,s2):
    n = len(s1)
    m = len(s2)
    
    if n > m:
        return True
    
    freqs1 = [0]*26
    freqs2 = [0]*26
    
    for ch in s1:
        freqs1[ord(ch) - ord('a')] += 1
    
    i = 0

    for j in range(m):
        # Add current character to freqs2
        freqs2[ord(s2[j]) - ord('a')] += 1

        # Maintain window size equal to s1
        if j - i + 1 > n:
            freqs2[ord(s2[i]) - ord('a')] -= 1
            i += 1

        # If the frequency maps match, return True
        if freqs1 == freqs2:
            return True

    return False
    
print(permutationInString("ab","eidbaooo"))
     

def permutationInStringother(s1,s2):
    windsize = len(s1)
    freq = {}
    
    for i in s1:
        freq[i] = freq.get(i,0)+1

    def isFreqsame(freq, windfreq):
            if freq == windfreq:
                return True
            else:
                return False
            
    for j in range(len(s2)):
        windidx = 0
        stringidx = j
        windFreq = {}
        while stringidx < len(s2) and windidx < windsize:
            windFreq[s2[stringidx]] = windFreq.get(s2[stringidx],0)+1
            stringidx  += 1
            windidx += 1
        if isFreqsame(freq,windFreq):
            return True
    return False
            
# print(permutationInStringother("ab","eidbaooo"))