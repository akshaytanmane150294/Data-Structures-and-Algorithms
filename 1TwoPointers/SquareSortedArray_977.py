

def SquareSortedArray(nums):
    n = len(nums)
    result = [0]*n
    j = n-1
    i = 0
    k = n-1
    while k >= 0:
        a = nums[i]*nums[i]
        b = nums[j]*nums[j]
        if a > b:
            result[k] = a
            i += 1
        else:
            result[k] = b
            j -= 1
        k -= 1
    return result


nums = [-4, -1, 0, 3, 10]
print(SquareSortedArray(nums))
