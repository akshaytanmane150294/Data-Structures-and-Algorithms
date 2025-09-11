

def distinctSubSeq(s, t):
    def solve(s, t, i, j, dp):

        if j == len(t):
            return 1
        if i == len(s):
            return 0
        if dp[i][j] != -1:
            return dp[i][j]
        if s[i] == t[j]:
            return solve(s, t, i+1, j+1, dp) + solve(s, t, i+1, j, dp)
        else:
            return solve(s, t, i+1, j, dp)
    dp = [[-1 for _ in range(1001)] for _ in range(1001)]
    return solve(s, t, 0, 0, dp)


s = "babgbag"
t = "bag"
print(distinctSubSeq(s, t))
