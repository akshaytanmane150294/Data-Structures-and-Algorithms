
def solve(str1,str2,n,m,dp):
    if n == 0 or m == 0:
        return 0
    if dp[n][m] is not None:
        return dp[n][m]
    if str1[n-1] == str2[m-1]:
        # dono match
        dp[n][m] = 1 + solve(str1, str2, n-1, m-1,dp)
        return dp[n][m]
    else:
        # dono match nhi kare
        dp[n][m] =  max(solve(str1, str2, n, m-1,dp), solve(str1, str2, n-1, m,dp))
        return dp[n][m]

def longestDecreaingSubque(arr):
    n = len(arr)
    arr1 = list(set(arr))
    arr2 = sorted(arr1)[::-1]
    m = len(arr)
    dp = [[None]*(m+1) for _ in range(n+1)]
    return solve(arr, arr2, n, m, dp)
# print(longestDecreaingSubque([1, 2, 5, 3, 2]))


from bisect import bisect_left
def binaryDecreasing(arr):
    n = len(arr)
    arr1 = [-x for x in reversed(arr)]
    sortedlist = []
    for x in arr1:
        idx = bisect_left(sortedlist, x)
        
        if idx == len(sortedlist):
            sortedlist.append(x)
        else:
            sortedlist[idx] = x
            
    return len(sortedlist)
print(binaryDecreasing([1,3,1]))



