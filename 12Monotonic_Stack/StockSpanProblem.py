def stockSpanProblem(arr):
    n = len(arr)
    stk = []
    ans = [0]*n
    for i in range(n):
        while stk and arr[stk[-1]] <= arr[i]:
            stk.pop()

        if len(stk) == 0:
            ans[i] = i + 1
        else:
            ans[i] = i-stk[-1]
        stk.append(i)
    return ans


arr = [100, 80, 60, 70, 60, 75, 85]
print(stockSpanProblem(arr))
