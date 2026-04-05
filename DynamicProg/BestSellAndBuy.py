

# Time Complexity: O(n)
# Space Complexity: O(n)
# where n is the number of elements in the prices array.

def solve(prices, i, minPrice, maxProfit, dp, n):
    if i == len(prices):
        dp[n] = maxProfit
        return dp[n]
    
    if dp[n] != -1:
        return dp[n]
    
    if minPrice > prices[i]:
        minPrice = prices[i]
    
    profit = prices[i] - minPrice
         
    maxProfit = max(maxProfit, profit)
    
    dp[n] = solve(prices, i+1, minPrice, maxProfit, dp, n)
    return dp[n]

def BestSellBuy(prices):
    n = len(prices)
    i = 0
    minPrice = float('inf')
    dp = [-1]*(n+1)
    return solve(prices, i, minPrice, 0, dp, n)
# print(BestSellBuy([7,1,5,3,6,4]))




#   Iterative solution

# Time complextiy = O(n)
# Space Complexity = O(1)

def BestSellBuyIterative(prices):
    minPrice = float('inf')
    maxProfit = 0
    for price in prices:
        minPrice = min(minPrice,price)
        maxProfit = max(maxProfit,price-minPrice)
    return maxProfit


print(BestSellBuyIterative([7,1,5,3,6,4]))
