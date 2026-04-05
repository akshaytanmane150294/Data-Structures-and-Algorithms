
def solve(str1,str2,n,m,dp):
    if n == 0 or m == 0:
        return 0
    if dp[n][m] != -1:
        return dp[n][m]
    if str1[n-1] == str2[m-1]:
        # dono match
        dp[n][m] = 1 + solve(str1, str2, n-1, m-1,dp)
        return dp[n][m]
    else:
        # dono match nhi kare
        dp[n][m] =  max(solve(str1, str2, n, m-1,dp), solve(str1, str2, n-1, m,dp))
        return dp[n][m]
    

def LongestIncreasingSubsequence(nums):
    n = len(nums)
    nums2 = list(set(nums))
    m = len(nums2)
    dp = [[0]*(m+1) for _ in range(n+1)]
    return solve(nums,nums2,n,m,dp)
# print(LongestIncreasingSubsequence([10,9,2,5,3,7,101,18]))



from bisect import bisect_left
def LIS(nums):
    n = len(nums)
    sortedlist = []
    out = []
    for x in nums:
        idx = bisect_left(sortedlist, x)
        
        if idx == len(sortedlist):
            sortedlist.append(x)
            
        else:
            sortedlist[idx] = x
            
    return len(sortedlist)
print(LIS([1,3,5,4,7]))