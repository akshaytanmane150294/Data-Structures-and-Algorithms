
def countSub(arr,sumsub1):
    arrsize = len(arr)
    dp = [[0]*(sumsub1 + 1) for _ in range(arrsize + 1)]
    dp[0][0] = 1
    for i in range(1, arrsize + 1):
        for j in range(sumsub1 + 1):
            if arr[i-1] <= j:
                dp[i][j] = dp[i-1][j] + dp[i-1][j - arr[i-1]]
            else:
                dp[i][j] = dp[i-1][j]
    return dp[i][j]
    
def targetSum(arr,target):
    n = len(arr)
    total = sum(arr)
    
    # total hamesa target se bad hona total > target
    if (target + total)%2 != 0 or total < abs(target):
        return 0
    
    sumsub1 = (target + total)//2
    
    return countSub(arr, sumsub1)

print(targetSum([1,1,1,1,1],3))