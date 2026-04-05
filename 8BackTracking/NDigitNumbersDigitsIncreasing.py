def solve(num, res, n):
    if n == 0:
        ans = 0
        for i in num:
            ans = ans * 10 + i
        res.append(ans)
        return 

    for i in range(1, 10):
        if len(num) == 0 or i > num[len(num)-1]:
            num.append(i)
            solve(num, res, n-1)
            num.pop()
    return res        


def digitNumberIncreasing(n):
    num = []
    res = []
    if n == 1:
        # 1 to 9 but range - 10
        for i in range(10):
            res.append(i)
        return res
    return solve(num, res, n)
print(digitNumberIncreasing(2))