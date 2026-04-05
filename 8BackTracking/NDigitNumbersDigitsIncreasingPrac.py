
def solve(num, res, N):
    if N == 0:
        ans = 0
        for val in num:
            ans = ans * 10 + val
        res.append(ans)
        return 
    
    for i in range(1, 10):
        if len(num) == 0 or i > num[len(num)-1]:
            num.append(i)
            solve(num, res, N-1)
            num.pop()
    return res


def NdigitNumPrac(N):
    num = []
    res = []
    if N == 0:
        return 0
    elif N == 1:
        for i in range(1, 10):
            res.append(i)
    else:
        return solve(num, res, N)

print(NdigitNumPrac(2))        
