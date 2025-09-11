

def knapsack(weights, price, w, n, dp):

    if (n == 0 or w == 0):
        return 0

    if dp[w][n] != -1:
        return dp[w][n]
    if (weights[n-1] <= w):
        dp[w][n] = max(price[n-1] + knapsack(weights, price, w-weights[n-1], n-1, dp),
                       knapsack(weights, price, w, n-1, dp))
        return dp[w][n]
    else:
        dp[w][n] = knapsack(weights, price, w, n-1, dp)
        return dp[w][n]


weights = [1, 3, 4, 5]
price = [1, 4, 5, 7]
w = 7
n = len(weights)
dp = [[-1 for _ in range(n+1)]for _ in range(w+1)]
max_value = knapsack(weights, price, w, n, dp)
print(max_value)
