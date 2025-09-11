

def solve(i, j, string, dp):
    if (i >= j):
        dp[i][j] = 1
        return dp[i][j]

    # repeat calculation avoid karte hain
    if dp[i][j] is not None:
        return dp[i][j]

    # same characters hain, toh ab check karna hai ki andar ka substring palindrome hai ya nahi
    if string[i] == string[j]:
        dp[i][j] = solve(i+1, j-1, string, dp)
    else:
        dp[i][j] = 0
    return dp[i][j]


def longestSubtringPalindrom(string):
    n = len(string)
    maxcount = float('-inf')
    sp = 0
    dp = [[None]*n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if solve(i, j, string, dp) == True:
                if j-i+1 > maxcount:
                    maxcount = j-i+1
                    sp = i
    return maxcount


string = "abbacc"
print(longestSubtringPalindrom(string))
