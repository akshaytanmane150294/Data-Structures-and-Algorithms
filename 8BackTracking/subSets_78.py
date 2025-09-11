

def solve(nums, i, temp, result):
    if i >= len(nums):
        result.append(list(temp))
        return
    temp.append(nums[i])
    solve(nums, i+1, temp, result)
    temp.pop()
    solve(nums, i+1, temp, result)
    return


def subsets(nums):
    temp = []
    result = list()
    solve(nums, 0, temp, result)
    return result


nums = [1, 2, 3]
print(subsets(nums))
