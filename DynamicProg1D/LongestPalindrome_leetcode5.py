def longestPalindrome(str):
    n = len(str)
    maxlen = -1
    starting_point = 0
    dp = [[-1 for _ in range(1001)] for _ in range(1001)]

    def solve(i, j):
        if (i >= j):
            return True

        if dp[i][j] != -1:
            return dp[i][j]

        if (str[i] == str[j]):
            dp[i][j] = solve(i+1, j-1)
            return dp[i][j]
        dp[i][j] = False
        return dp[i][j]

    for i in range(n):
        for j in range(i, n):
            if (solve(i, j) == True):
                if (j-i+1 > maxlen):
                    maxlen = j-i+1
                    starting_point = i
    return str[starting_point:maxlen+starting_point]


# str = "cbbd"
str = "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"
print(longestPalindrome(str))
