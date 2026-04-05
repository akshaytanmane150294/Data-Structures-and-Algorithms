



def lcs(str1,str2,n,m,dp):
    if n == 0 or m == 0:
        return 0
    
    if dp[n][m] != -1:
        return dp[n][m]
    
    if str1[n-1] == str2[m-1]:
        dp[n][m] = 1 + lcs(str1, str2, n-1, m-1, dp)
        return dp[n][m]
    else:
        dp[n][m] = max( lcs(str1, str2, n-1, m, dp), lcs(str1, str2,n,m-1,dp))
        return dp[n][m]

def minNumberdeletionpalidrome(str1):
    
    str2 = str1[::-1]
    n = len(str1)
    m = len(str2)
    dp = [[-1]*(m+1) for _ in range(n+1)]
    
    lpscount = lcs(str1, str2, n, m, dp)
    
    minnumDeletepalindrome = len(str1) - lpscount
    return minnumDeletepalindrome
print(minNumberdeletionpalidrome("aebcbda"))