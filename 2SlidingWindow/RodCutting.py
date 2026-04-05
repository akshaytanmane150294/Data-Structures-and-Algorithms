
def solve(arr, i, j, start, end):
    if start > end:
        return 0
    
    
    minAns = float('inf')
    
    for k in range(start, end+1):
        temp = j - i + solve(arr, i, arr[k], start, k-1) + solve(arr, arr[k], j, k+1, end)
        minAns = min(minAns, temp)
    return minAns

def rodcutting(n,arr):
    m = len(arr)
    start = 0
    end = m-1
    arr.sort()
    return solve(arr, 0, n, start, end, {})
print(rodcutting(9,[5,6,1,4,2]))