



def minCostTocutStick(n, cuts):
    
    arrSize = len(cuts)
    
    totalCost = cuts
    dp = [[0]*(n + 1) for _ in range(arrSize+1)]
    dp[0][0] = 1
    
    for i in range(arrSize+1):
        for j in range(n+1):
            if cuts[i-1] >= j:
                dp[i][j] = min(totalCost[i-1] + dp[i][j - cuts[i-1]], dp[i-1][j])
            else:
                dp[i][j] = dp[i-1][j]
    return dp[i][j]

print(minCostTocutStick(7, [1,3,4,5]))
    