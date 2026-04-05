

def solve(s, idx, temp, res, hsh):
    if idx == len(s):
        res.append(temp.copy())
        return
    
    for i in range(idx, len(s)):
        substring = s[idx:i+1]
        if substring in hsh:
            temp.append(substring)
            solve(s, i+1, temp, res, hsh)
            
            #backTracking
            temp.pop()
    return res

def wordBreak(string):
    res = []
    temp = []
    hsh =  ["apple","pen"]
    res =  solve(string, 0, temp, res, hsh)
    return True if res else False
print(wordBreak("applepenapple"))