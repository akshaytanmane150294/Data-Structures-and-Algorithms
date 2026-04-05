
def isPalin(str):
    return str == str[::-1]

def solve( s, i, j, dp):
    if i >= j or isPalin(s[i:j+1]):
        dp[i][j] = 0
        return 0
    
    if dp[i][j] != -1:
        return dp[i][j]

    minAns = float('inf')

    for k in range(i, j):
        if isPalin(s[i:k+1]):
            tempAns = 1 + solve(s, k+1, j, dp)
            if tempAns < minAns:
                minAns = tempAns

    dp[i][j] = minAns
    return dp[i][j]

def minCut( s: str) -> int:
    n = len(s)
    i = 0
    j = n-1
    dp =  [[-1]*(n+1)for _ in range(n+1)]
    return solve(s, i, j, dp)
print(minCut("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"))