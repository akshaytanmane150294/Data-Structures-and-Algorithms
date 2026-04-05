def isPalindrome(string):
    return string == string[::-1]

def solve(s,palidromepart,ans):
    if len(s) == 0:
        ans.append(list(palidromepart))
        return
    
    for i in range(len(s)):
        part = s[:i+1]
        if isPalindrome(part):
            palidromepart.append(part)
            solve(s[i+1:], palidromepart, ans)
            palidromepart.pop()
    return ans
        
def partition(s):
    ans = []
    palidromepart = []
    return solve(s,palidromepart,ans)
             
print(partition("aab"))