def solve(s1, s2, s3, i, j, dp):
    if i < 0 and j < 0:
        return True
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    k = i + j + 1  # current index in s3
    ans = False
    if i >= 0 and s1[i] == s3[k]:
        ans = solve(s1, s2, s3, i-1, j, dp)
    
    if not ans and j >= 0 and s2[j] == s3[k]:
        ans = solve(s1, s2, s3, i, j-1, dp)
    
    dp[i][j] = ans
    return ans


def interleavingString(s1, s2, s3):
    n = len(s1)
    m = len(s2)
    if n + m != len(s3):
        return False
    dp = [[-1]*m for _ in range(n)]
    return solve(s1, s2, s3, n-1, m-1, dp)


print(interleavingString("aabcc",'dbbca','aadbbcbcac'))