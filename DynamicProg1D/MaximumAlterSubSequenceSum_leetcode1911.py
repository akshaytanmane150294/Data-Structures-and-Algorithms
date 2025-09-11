def maxAlternatingSum(nums):
    sumEven, sumOdd = 0, 0
    for i in range(len(nums)-1, -1, -1):
        tmpEven = max(sumOdd+nums[i], sumEven)
        tmpOdd = max(sumEven-nums[i], sumOdd)
        sumEven, sumOdd = tmpEven, tmpOdd
    return sumEven


print(maxAlternatingSum([4, 2, 5, 3]))
# def maxAlternatingSum(nums):
#     n = len(nums)
#     t = [[-1] * 2 for _ in range(100000)]

#     def rec(index, nums, flag):
#         if index >= n:
#             return 0

#         if t[index][int(flag)] != -1:
#             return t[index][int(flag)]

#         skip = rec(index+1, nums, flag)

#         val = nums[index]
#         if not flag:  # (flag == false)
#             val = -val

#         take = rec(index+1, nums, not flag) + val
#         t[index][int(flag)] = max(skip, take)

#         return t[index][int(flag)]

#     return rec(0, nums, True)


# print(maxAlternatingSum([4, 2, 5, 3]))
