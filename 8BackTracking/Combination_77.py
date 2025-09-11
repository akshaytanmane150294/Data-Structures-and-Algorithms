
def solve(n, i, result, temp, k):
    if i > n+1:
        return
    if k == 0:
        result.append(list(temp))
        return
    temp.append(i)
    solve(n, i+1, result, temp, k-1)
    temp.pop()
    solve(n, i+1, result, temp, k)
    return


def Combination(n, k):
    temp = []
    result = []
    solve(n, 1, result, temp, k)
    return result


n = 4
k = 2
print(Combination(n, k))
