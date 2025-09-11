class Solution:
    def canJump(self, nums) -> bool:
        n = len(nums)
        goal = n-1
        ans = 0
        for i in range(n-1, -1, -1):
            if i + nums[i] >= goal:
                ans += 1
                goal = i
        if goal == 0:
            return True
        else:
            return False
