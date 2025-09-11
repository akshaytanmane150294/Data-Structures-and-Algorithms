def removeDuplicates(nums):
    size = len(nums)
    j = 1
    i = 0
    while j < size:
        if nums[i] != nums[j]:
            i += 1
            nums[i] = nums[j]
        j += 1
    return i+1


nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
print(removeDuplicates(nums))
