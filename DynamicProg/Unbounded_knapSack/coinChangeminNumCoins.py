
def coinChange(coins,amount) -> int:
    n = len(coins)
    dp = [[float('inf')] * (amount+1) for _ in range(n+1)]

    # Base condition
    for i in range(1,n+1):
        dp[i][0] = 0
        
    # sirf  coin reuse karke min coins fill
    for j in range(1, amount+1):
        if j % coins[0] == 0:
            dp[1][j] = j // coins[0]
        else:
            dp[1][j] = float('inf')
    
    for i in range(2, n+1):
        for j in range(1, amount+1):
            if coins[i-1] <= j:
                dp[i][j] = min(1 + dp[i][j-coins[i-1]], dp[i-1][j])
            else:
                dp[i][j] = dp[i-1][j]
                
    ans = dp[n][amount]

    return ans if ans != float('inf') else -1
    
print(coinChange([2], 3))

