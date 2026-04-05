
def solve(str1, i, j, memo):
    if i > j:
        return 0
    if (i,j) in memo:
        return memo[(i,j)]
    
    res = solve(str1, i, j-1, memo) + 1
    # minans = float('inf')
    for k in range(i, j):
        if str1[k] == str1[j]:
            res = min(res, solve(str1,i,k,memo) + solve(str1,k+1,j-1, memo))
            # minans = min(minans, res)
    memo[(i,j)] = res
    return memo[(i,j)]

def strangePriter(str1):
    n = len(str1)
    i = 0 
    j = n-1
    return solve(str1, i, j, {})
print(strangePriter("aba"))