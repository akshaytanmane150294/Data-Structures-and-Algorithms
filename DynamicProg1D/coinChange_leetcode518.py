
def coinChange(coins, amount):
    n = len(coins)

    def solve(index, coins, amount, n, dp):
        if (amount == 0):
            return 1
        if (index == n):
            return 0
        if dp[index][amount] != -1:
            return dp[index][amount]
        # Ager coins[index] bada hai amount se to skip.
        if (amount < coins[index]):
            dp[index][amount] = solve(index+1, coins, amount, n, dp)
            return dp[index][amount]
        # Ager amount we are taking.
        take = solve(index, coins, amount-coins[index], n, dp)
        skip = solve(index+1, coins, amount, n, dp)
        dp[index][amount] = take + skip
        return dp[index][amount]
    dp = [[-1 for _ in range(amount+1)] for _ in range(len(coins)+1)]
    return solve(0, coins, amount, n, dp)


# coins = [1, 3, 4, 5]
# amount = 7
coins = [1, 2, 5]
amount = 4
print(coinChange(coins, amount))
