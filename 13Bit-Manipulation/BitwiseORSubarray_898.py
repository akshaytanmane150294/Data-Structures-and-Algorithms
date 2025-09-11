

def bitwiseORSubarray(arr):
    n = len(arr)
    res = set()
    prev = set()

    for num in arr:
        curr = {num}
        for x in prev:
            curr.add(x | num)
        res.update(curr)
        prev = curr

    return len(res)


print(bitwiseORSubarray([1, 2, 4]))
