# def solve(nums, idx, temp, result):
#     if idx <= len(nums):
#         if temp not in result:
#             result.append(list(temp))

#     if idx == len(nums):
#         return

#     for i in range(idx, len(nums)):
#         if i > idx and nums[i] == nums[i-1]:
#             continue
#         temp.append(nums[idx])
#         solve(nums, idx+1, temp, result)
#         temp.pop()
#         solve(nums, idx+1, temp, result)
#         return


def solve(nums, idx, temp, result):
    if idx == len(nums):
        result.append(list(temp))
        return

    temp.append(nums[idx])
    solve(nums, idx+1, temp, result)
    temp.pop()
    new_idx = idx+1
    while new_idx < len(nums) and nums[new_idx] == nums[new_idx-1]:
        new_idx += 1
    solve(nums, new_idx, temp, result)
    return


def subsetsWithDup(nums):
    temp = []
    result = []
    nums.sort()
    solve(nums, 0, temp, result)
    return result


nums = [4, 4, 4, 1, 4]
print(subsetsWithDup(nums))
