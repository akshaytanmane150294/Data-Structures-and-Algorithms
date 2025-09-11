def foursumTwoPOinter(nums, target):
    n = len(nums)
    nums.sort()
    ans = []

    for i in range(n):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        for j in range(i + 1, n):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            k = j + 1
            m = n - 1
            while k < m:
                total = nums[i] + nums[j] + nums[k] + nums[m]
                if total < target:
                    k += 1
                elif total > target:
                    m -= 1
                else:
                    ans.append([nums[i], nums[j], nums[k], nums[m]])
                    k += 1
                    m -= 1

                    while k < m and nums[k] == nums[k - 1]:
                        k += 1
                    while k < m and nums[m] == nums[m + 1]:  # ✅ This is now safe
                        m -= 1
    return ans
print(foursumTwoPOinter([1,0,-1,0,-2,2], 0))