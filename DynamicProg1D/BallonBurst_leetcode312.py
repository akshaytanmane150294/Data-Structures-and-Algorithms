

def bollonBurst(nums):
    nums = [1] + nums + [1]
    dp = {}

    def solve(left, right):
        if left > right:
            return 0
        if (left, right) in dp:
            return dp[(left, right)]
        dp[(left, right)] = 0

        for i in range(left, right+1):
            coins = nums[left-1] * nums[i] * nums[right+1]
            coins += solve(i+1, right) + solve(left, i-1)
            dp[(left, right)] = max(dp[(left, right)], coins)
        return dp[(left, right)]

    return solve(1, len(nums)-2)


nums = [1, 5]
print(bollonBurst(nums))
