

def isPalindrome(substr):
    return substr == substr[::-1]

def solve(s, res, path):
    if len(s) == 0:
        res.append(path.copy())
        return 
    
    for i in range(len(s)):
        substr = s[:i+1]
        if isPalindrome(substr):
            path.append(substr)
            solve(s[i+1:],res,path)
            path.pop()
    return res       

def PalindromePartPrac(string):
    res = []
    path = []
    return solve(string, res, path)
    
print(PalindromePartPrac("bcbddxy"))