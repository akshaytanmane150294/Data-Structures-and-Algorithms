
# Example with 2D Memo (Top-Down Knapsack)
def solve(arr, target, idx, dp):
    if target == 0:
        return True
    
    if target < 0 or idx >= len(arr):
        return False
    
    if dp[idx][target] != -1:
        return dp[idx][target]
    
    if target >= arr[idx]:
        take = solve(arr, target-arr[idx], idx+1)
    nottake = solve(arr, target, idx+1)
    
    dp[idx][target] = take or nottake
    
    return dp[idx][target]

def PartitionEqualsum(arr):
    n = len(arr)
    total = sum(arr)
    
    if total%2  != 0:
        return False
    
    newTarget = total // 2
    # 2d matrix 
    dp = [[-1]* (newTarget+1) for _ in range(len(arr))]
    return solve(arr, newTarget, 0, dp)
print(PartitionEqualsum([1,5,11,5]))    
