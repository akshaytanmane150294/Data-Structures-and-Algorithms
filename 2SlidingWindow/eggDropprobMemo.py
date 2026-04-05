
def solve(e, f, memo):
    if f == 0 or f == 1:
        return f

    if (e, f) in memo:
        return memo[(e, f)]
        
    if e == 1:
        return f
    
    ansMin = float('inf')
    
    # for k in range(1, f+1):
    #     temp = 1 + max(solve(e-1, k-1, memo), solve(e, f-k, memo))
    #     ansMin = min(ansMin, temp)
    
    # Binary Search
    low = 1
    high = f
    while low <= high:
        mid = (high + low)//2
        a = solve(e-1, mid-1, memo)
        b = solve(e, f-mid, memo)
        temp = 1 + max(a, b)
        ansMin = min(ansMin, temp)
        if a > b:
            high = mid - 1
        else:
            low = mid + 1
    memo[(e, f)] = ansMin
    return memo[(e, f)]


def superEggDrop( k: int, n: int) -> int:
    return solve(k, n, {})
print(superEggDrop(2, 6))