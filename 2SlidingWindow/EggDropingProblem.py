
def solve(e, f):
    if f == 0 or f == 1:
        return f
    
    if e == 1:
        return f
    
    ansMin = float('inf')
    
    for k in range(1, f+1):
        temp = 1 + max(solve(e-1, k-1), solve(e, f-k))
        ansMin = min(ansMin, temp)
    return ansMin


def superEggDrop(k: int, n: int) -> int:
    return solve(k, n)
print(superEggDrop(1, 2))