"""
   This code is Memoization or without Dynamic prog
"""


def HouseRobber(nums):
    n = len(nums)
    lst = [-1]*1000

    def rec(nums, n):
        if lst[n] != -1:
            return lst[n]

        if (n <= 1):
            lst[n] = 0
            return lst[n]
        elif (n == 2):
            lst[n] = min(nums[0], nums[1])
            return lst[n]
        else:
            lst[n] = min(rec(nums, n-1)+nums[n-1], rec(nums, n-2)+nums[n-2])
            return lst[n]
    return rec(nums, n)

# This code is Without Memoization


# print(HouseRobber([2, 7, 9, 3, 1]))
print(HouseRobber([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]))
# print(HouseRobber([2, 7]))

"""
   This code is without Memoization or without Dynamic prog
"""


# def HouseRobber(nums):
#     n = len(nums)

#     def rec(nums, n):
#         if (n <= 1):
#             return 0
#         elif (n == 2):
#             return min(nums[0], nums[1])
#         else:
#             return min(rec(nums, n-1)+nums[n-1], rec(nums, n-2)+nums[n-2])
#     return rec(nums, n)

# This code is Without Memoization


# print(HouseRobber([2, 7, 9, 3, 1]))
# print(HouseRobber([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]))
# print(HouseRobber([2, 7]))
