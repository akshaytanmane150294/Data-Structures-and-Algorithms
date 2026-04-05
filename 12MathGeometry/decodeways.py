def solve(str1,i, dp):
    if i < 0:
        return 1
    
    if dp[i] != -1:
        return dp[i]
    
    ans = 0
    if str1[i] != "0":
        ans += solve(str1,i-1, dp)
    
    if i > 0 and 10 <= int(str1[i-1:i+1]) <= 26:
        ans += solve(str1,i-2, dp)
    
    dp[i] = ans
    return dp[i]

def decodeways(str1):
    n = len(str1)
    dp = [-1]*n
    return solve(str1,n-1, dp)
print(decodeways("12"))