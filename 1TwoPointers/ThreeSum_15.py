def threeSum(nums):
    n = len(nums)
    if n < 3:
        return {}
    # sort the array
    nums.sort()
    result = []

    def twoSum(nums, target, i, j):
        while i < j:
            # shifting
            if nums[i] + nums[j] < target:
                i += 1
            elif nums[i] + nums[j] > target:
                j -= 1
            else:
                # Skiping Duplicate
                while i < j and nums[i] == nums[i+1]:
                    i += 1
                while i < j and nums[j] == nums[j-1]:
                    j -= 1
                result.append([-target, nums[i], nums[j]])
                i += 1
                j -= 1

    for i in range(n):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        # fixed the n1
        n1 = nums[i]
        target = -n1
        # find the n1,and n2
        twoSum(nums, target, i+1, n-1)
    return result


nums = [-1, 0, 1, 2, -1, -4]
print(threeSum(nums))
