def longestCommonSubsequence(text1, text2):
    def solve(s1, s2, i, j, dp):
        if (i >= len(s1) or j >= len(s2)):
            return 0
        if (dp[i][j] != -1):
            return dp[i][j]
        if (s1[i] == s2[j]):
            dp[i][j] = 1 + solve(s1, s2, i+1, j+1, dp)
            return dp[i][j]
        else:
            dp[i][j] = max(solve(s1, s2, i, j+1, dp),
                           solve(s1, s2, i+1, j, dp))
            return dp[i][j]
    dp = [[-1 for _ in range(1001)] for _ in range(1001)]
    return solve(s1, s2, 0, 0, dp)


s1 = "abcde"
s2 = "ace"
print(longestCommonSubsequence(s1, s2))
