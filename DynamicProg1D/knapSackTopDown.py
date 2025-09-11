
def knapsack(weights, price, w, n, dp):
    for i in range(1, n+1):
        for j in range(1, w+1):
            if weights[n-1] <= j:
                dp[i][j] = max(price[i-1] + dp[i-1][j-weights[i-1]],
                               dp[i-1][j])
            else:
                dp[i-1][j]
    return dp[n][w]


weights = [1, 3, 4, 5]
price = [1, 4, 5, 7]
w = 7
n = len(weights)
dp = [[-1 for _ in range(w+1)] for _ in range(n+1)]
for i in range(n+1):
    dp[i][0] = 0
for j in range(w+1):
    dp[0][j] = 0

max_value = knapsack(weights, price, w, n, dp)
print(max_value)
