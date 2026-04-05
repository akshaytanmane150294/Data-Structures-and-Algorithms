
def maxSquareAreaMatrix(mat):
    n = len(mat)
    m = len(mat[0])
    
    dp = [[0]*m for _ in range(n)]
    maxCount = 0
    for i in range(n):
        for j in range(m):
            if mat[i][j] == '1':
                if i == 0 and j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = 1+min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])
                    
                maxCount = max(maxCount,dp[i][j])
    return maxCount * maxCount

print(maxSquareAreaMatrix([["1","0","1","0","0"],
                           ["1","0","1","1","1"],
                           ["1","1","1","1","1"],
                           ["1","0","0","1","0"]]))