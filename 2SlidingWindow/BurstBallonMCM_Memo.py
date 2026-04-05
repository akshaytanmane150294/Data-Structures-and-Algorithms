class Solution:
    def solve(self, nums, i, j, dp):
        if i >= j:
            return 0
        
        if dp[i][j] != -1:
            return dp[i][j]

        maxCount = 0
        for k in range(i, j):
            tempAns = self.solve(nums, i, k, dp) + self.solve(nums, k+1, j, dp) + nums[i-1]* nums[k] * nums[j]

            if tempAns > maxCount:
                maxCount = tempAns

        dp[i][j] = maxCount
        return dp[i][j]

    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums)
        
        nums1 = [0]*(n+2)
        m = len(nums1)
        nums1[0] = 1
        nums1[m-1] = 1
        for i in range(1, len(nums)+1):
            nums1[i] = nums[i-1]
        i = 1
        j = m-1
        dp = [[-1]*(m+1)for _ in range(m+1)]
        return self.solve(nums1, i, j, dp)