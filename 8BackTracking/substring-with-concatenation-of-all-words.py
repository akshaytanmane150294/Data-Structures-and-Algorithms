
def stringMatchlps(s, pattern):
    n = len(s)
    m = len(pattern)
    
    for i in range(n-m):
        first = i
        second = 0
        while second < m:
            if s[first] != pattern[second]:
                break
            else:
                first += 1
                second += 1
                
        if second == m:
            return first - second
    
def permutationofWord(s, words):
    k = len(words)
    n = len(words)
    ans = []
    while k:
        val = words[len(words)-1]
        for i in range(n-2, -1, -1):
            words[i+1] = words[i] 
        words[i] = val
        ans.append(''.join(map(str, words)))
        k -= 1
    res = []
    for i in range(len(ans)):
        res.append(stringMatchlps(s, ans[i]))
    
    
print(permutationofWord("barfoofoobarthefoobarman",["bar","foo","the"]))