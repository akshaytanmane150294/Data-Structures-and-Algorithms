
def change( amount, coins) -> int:
    n = len(coins)
    dp = [ [0] * (amount+1) for _ in range(n+1)]

    dp[0][0] = 1

    for i in range(1, n+1):
        for j in range(amount+1):
            if coins[i-1] <= j:
                dp[i][j] = dp[i-1][j] + dp[i][j-coins[i-1]]
            else:
                dp[i][j] = dp[i-1][j]
    return dp[i][j]

print(change(5, [1,2,5]))