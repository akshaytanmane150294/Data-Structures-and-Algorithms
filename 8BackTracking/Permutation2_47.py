

def solve(nums, hsh, temp, result):
    if len(temp) == len(nums):
        result.append(temp[:])
        return

    for numnew in hsh:
        if hsh[numnew] > 0:
            temp.append(numnew)
            hsh[numnew] -= 1

            solve(nums, hsh, temp, result)
            temp.pop()
            hsh[numnew] += 1


def permuteUnique(nums):
    temp = []
    result = []
    hsh = {}
    for num in nums:
        hsh[num] = hsh.get(num, 0)+1
    solve(nums, hsh, temp, result)
    return result


nums = [1, 1, 2]
print(permuteUnique(nums))
