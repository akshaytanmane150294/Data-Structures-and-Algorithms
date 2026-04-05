

def solve(str1,str2,n,m):

    if n == 0 or m == 0:
        return 0
    
    if str1[n-1] == str2[m-1]:
        # dono match
        return 1 + solve(str1, str2, n-1, m-1)
    else:
        # dono match nhi kare
        return max(solve(str1, str2, n, m-1), solve(str1, str2, n-1, m))
    
def LongestCommonSubsequence(str1, str2):
    n = len(str1)
    m = len(str2)
    return solve(str1,str2,n,m)
print(LongestCommonSubsequence('ABCDGH', 'AEDFHR'))