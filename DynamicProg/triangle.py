def triangle(triangle):
    n = len(triangle)
    dp = triangle[-1][:]
    
    for i in range(n-2,-1,-1):
        for j in range(len(triangle[i])):
            dp[j] = triangle[i][j] + min(dp[j],dp[j+1])
    return dp[0]

print(triangle([[2],[3,4],[6,5,7],[4,1,8,3]]))