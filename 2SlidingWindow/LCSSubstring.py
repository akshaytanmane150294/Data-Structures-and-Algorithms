class Solution:
    def solve(self, nums1, nums2, i, j, dp):
        if i == 0 or j == 0:
            return 0

        if dp[i][j] != -1:
            return dp[i][j]

        if nums1[i-1] == nums2[j-1]:
            dp[i][j] = 1 + self.solve(nums1, nums2, i-1, j-1, dp)
        else:
            dp[i][j] = 0

        self.best = max(self.best, dp[i][j])  # ✅ global max track karo
        return dp[i][j]

    def findLength(self, nums1, nums2):
        n, m = len(nums1), len(nums2)
        dp = [[-1] * (m+1) for _ in range(n+1)]
        self.best = 0  # ✅ real global answer

        # ✅ har i, j se recursion start karo
        for i in range(n, 0, -1):
            for j in range(m, 0, -1):
                self.solve(nums1, nums2, i, j, dp)

        return self.best  # ✅ global longest substring return
