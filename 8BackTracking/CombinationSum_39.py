
def solve(arr, i,  result, temp, target):
    if i == len(arr) or target < 0:
        return
    if target == 0:
        if temp not in result:
            result.append(list(temp))
        return
    temp.append(arr[i])
    solve(arr, i+1, result, temp, target-arr[i])
    solve(arr, i,  result, temp, target-arr[i])
    temp.pop()
    solve(arr, i+1,  result, temp, target)
    return


def combinationSum(candidates, target):
    temp = list()
    result = list()
    solve(candidates, 0, result, temp, target)
    return result


candidates = [2, 3, 5]
target = 8
print(combinationSum(candidates, target))
