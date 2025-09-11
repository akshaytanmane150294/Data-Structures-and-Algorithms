
def solve(nums, temp, result):
    if len(temp) >= len(nums):
        result.append(list(temp))
        return

    for idx in range(len(nums)):
        if nums[idx] not in temp:
            temp.append(nums[idx])
            solve(nums, temp, result)
            temp.pop()
    return


def permute(nums):
    result = []
    temp = []
    solve(nums, temp, result)
    return result


nums = [1, 2, 3]
print(permute(nums))
