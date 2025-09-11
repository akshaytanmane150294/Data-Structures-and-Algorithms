def sortColors(nums):
    n = len(nums)
    i = 0
    j = 0
    k = n-1
    while (j <= k):
        if nums[j] == 1:
            j += 1
        elif nums[j] == 2:
            # inline swaping
            nums[j], nums[k] = nums[k], nums[j]
            # temp = nums[j]
            # nums[j] = nums[k]
            # nums[k] = temp
            k -= 1
        else:
            nums[j], nums[i] = nums[i], nums[j]
            i += 1
            j += 1
    return nums


nums = [2, 0, 2, 1, 1, 0]
print(sortColors(nums))
