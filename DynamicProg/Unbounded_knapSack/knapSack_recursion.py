def solve(wt, val, w, n, dp):
    if n == 0 or w == 0:
        return 0
    
    if dp[n][w] != -1:
        return dp[n][w]
    
    if wt[n-1] <= w:
        dp[n][w] = max(
            val[n-1] + solve(wt, val, w - wt[n-1], n - 1, dp),
            solve(wt, val, w, n - 1, dp)
        )
        
        return dp[n][w]
    else:
        dp[n][w] =  solve(wt, val, w, n - 1, dp)
        return dp[n][w]
    
# Recurtion + Memoization
def knapSack(wt, val, w):
    n = len(val)
    dp = [[-1]*(w+1) for i in range(n+1)]
    
    return solve(wt, val, w, n,dp)

budget = 10
cost   = [2, 3, 5, 4, 6]
profit = [6, 5, 8, 7, 9]

print(knapSack(cost, profit, budget))
