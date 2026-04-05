
def solve( s, idx, temp, res, hsh):
    if idx == len(s):
        res.append(' '.join(temp))
        return
    
    for i in range(idx, len(s)):
        substring = s[idx:i+1]
        if substring in hsh:
            temp.append(substring)
            solve(s, i+1, temp, res, hsh)
            
            #backTracking
            temp.pop()

    return res

def wordBreak(s, wordDict):
    res = []
    temp = []
    # hsh =  ["apple","pen"]
    res = solve(s, 0, temp, res, wordDict)
    return res
print(wordBreak("catsanddog",["cat","cats","and","sand","dog"]))

