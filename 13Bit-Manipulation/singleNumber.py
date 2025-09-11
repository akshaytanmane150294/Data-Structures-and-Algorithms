def singleNumber(nums):
    if nums is None:
        return 0
    hsh = {}
    for i in range(len(nums)):
        hsh[nums[i]] = hsh.get(nums[i], 0)+1

    for k, v in hsh.items():
        if v == 1:
            return k


print(singleNumber([2, 2, 3, 2]))
