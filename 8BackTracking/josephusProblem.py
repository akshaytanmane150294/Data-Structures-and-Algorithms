



def solve(arr, index, k, ans):
    if len(arr) == 1:
        ans[0] = arr[0]
        return ans[0]
    
    index = (index + k) % len(arr)
    
    arr.pop(index)
    solve(arr, index, k, ans)
    return ans[0] 

def josephusProb(n, k):
    arr = [0]*n
    for i in range(1, n+1):
        arr[i-1] = i
    k = k-1
    ans = [float('-inf')]
    index = 0
    return solve(arr, index, k, ans)
print(josephusProb(14, 2))

# Constant space
def findTheWinner(n, k) -> int:
        i = 1
        ans = 0
        while i <= n:
            ans = (ans + k) % i
            i += 1
        return ans + 1

# print(findTheWinner(14, 2))