

def Longest_Palindromic_Subsequence(str):
    n = len(str)

    def solve(i, j, dp):
        if (i > j):
            return 0
        if (i == j):
            return 1

        if dp[i][j] != -1:
            return dp[i][j]

        if (str[i] == str[j]):
            dp[i][j] = 2 + solve(i+1, j-1, dp)
            return dp[i][j]
        else:
            dp[i][j] = max(solve(i+1, j, dp), solve(i, j-1, dp))
            return dp[i][j]
    dp = [[-1 for _ in range(1001)] for _ in range(1001)]
    return solve(0, n-1, dp)


str = "cbbd"
print(Longest_Palindromic_Subsequence(str))
