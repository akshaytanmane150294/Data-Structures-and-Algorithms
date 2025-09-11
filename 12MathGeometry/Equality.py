# cook your dish here
def equality(arr):
    n = len(arr)
    # arr = list(map(int, input().split()))
    sum = 0
    res = []
    for i in arr:
        sum += i
    d = int(sum/(n-1))
    for val in arr:
        res.append(d - val)
    print(' '.join(map(str, res)))


print(equality([9, 6, 5]))
