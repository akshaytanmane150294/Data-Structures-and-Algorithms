def PalindromicSubstrings(str):
    n = len(str)
    dp = [[-1 for _ in range(1001)] for _ in range(1001)]

    def solve(i, j, str):
        if (i > j):
            return True
        if dp[i][j] != -1:
            return dp[i][j]
        if (str[i] == str[j]):
            dp[i][j] = solve(i+1, j-1, str)
            return dp[i][j]
        dp[i][j] = False
        return dp[i][j]

    count = 0
    for i in range(n):
        for j in range(i, n):
            if (solve(i, j, str) == True):
                count += 1
    return count


str = "abc"
print(PalindromicSubstrings(str))
