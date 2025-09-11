

def StocbuySEll(prices):
    maxBuy = 0
    bestbuy = prices[0]
    n = len(prices)
    for i in range(1, n):
        if prices[i] > bestbuy:
            maxBuy = max(maxBuy, prices[i]-bestbuy)
        bestbuy = min(bestbuy, prices[i])
    return maxBuy


# 2nd Approach Recursion O(2^n) time complexicity and space com = 0(n)
def solve(idx, mode, n, prices, dp):
    if idx == n:
        return 0
    if dp[idx][mode] is not None:
        return dp[idx][mode]

    if mode == 1:
        buy = -prices[idx]+solve(idx+1, 0, n, prices, dp)
        notbuy = 0+solve(idx+1, 1, n, prices, dp)
        dp[idx][mode] = max(buy, notbuy)
    else:
        sell = prices[idx]+solve(idx+1, 1, n, prices, dp)
        notsell = 0 + solve(idx+1, 0, n, prices, dp)
        dp[idx][mode] = max(sell, notsell)
    return dp[idx][mode]


def sTockBuySellRecurtion(prices):
    n = len(prices)
    buy = 1
    sell = 0
    # dp = [[-1 for _ in range(n)] for _ in range(n)]
    dp = [[None]*2 for _ in range(n)]
    return solve(0, buy, n, prices, dp)


prices = [7, 1, 5, 3, 6, 4]
print(sTockBuySellRecurtion(prices))
