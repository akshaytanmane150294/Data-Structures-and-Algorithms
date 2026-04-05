
def solve(n, dp):
    if n <= 1:
        dp[n] = n
        return dp[n]
    elif dp[n] != -1:
        return dp[n]
    else:
        dp[n] = solve(n-1, dp) + solve(n-2, dp)
        return dp[n]


def fibonacci(n):
    dp = [-1]*(n+1)
    return solve(n,dp)
print(fibonacci(7))