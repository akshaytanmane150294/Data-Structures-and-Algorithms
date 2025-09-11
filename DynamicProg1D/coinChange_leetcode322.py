
def coinChange(coins, amount):
    dp = [amount+1] * (amount+1)  # because we will go 0....amount
    print(dp)
    dp[0] = 0
    for a in range(1, amount+1):
        for c in coins:
            if a-c >= 0:
                dp[a] = min(dp[a], 1 + dp[a-c])

    if dp[amount] != amount + 1:
        return dp[amount]
    else:
        return -1


# coins = [1, 3, 4, 5]
# amount = 7
coins = [1, 2, 5]
amount = 4
print(coinChange(coins, amount))
