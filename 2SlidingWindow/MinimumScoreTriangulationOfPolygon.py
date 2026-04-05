class Solution:
    def solve(self, values, i, j, dp):
        if i >= j:
            return 0
        
        if dp[i][j] != -1:
            return dp[i][j]
        
        ansMin = float('inf')

        for k in range(i, j):
            tempAns = self.solve(values,i,k, dp ) + self.solve(values,k+1,j, dp)+(values[i-1]*values[k]*values[j])
            ansMin = min(ansMin, tempAns)
            
        dp[i][j] = ansMin
        return dp[i][j]


    def minScoreTriangulation(self, values: List[int]) -> int:
        n = len(values)
        i = 1
        j = n-1
        dp = [[-1]*(n+1) for _ in range(n+1)]
        return self.solve(values, i, j, dp)