

def minNumberOfCoins(N, coins):
    res = []
    minCoin = 0
    i = 0
    # coins = [1, 2, 5, 10]
    coins.sort(reverse=True)
    while N:
        count = N // coins[i]
        while count:
            res.append(coins[i])
            count -= 1
        N %= coins[i]
        i += 1
    return res
print(minNumberOfCoins(39, [1, 2, 5, 10]))