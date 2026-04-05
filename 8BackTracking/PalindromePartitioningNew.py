def isPalidrome(newstr):
    return newstr == newstr[::-1]

def solve(newstr,  res, pali):
    if len(newstr) == 0:
        res.append(pali.copy())
        return 
    
    for i in range(len(newstr)):
        substring = newstr[:i+1]
        if isPalidrome(substring):
            pali.append(substring)
            solve(newstr[i+1:],res, pali)
            pali.pop()
    return res

def palindromePart(string):
    res = []
    newstr = string
    pali = []
    return solve(newstr,  res, pali)

print(palindromePart("geeks"))