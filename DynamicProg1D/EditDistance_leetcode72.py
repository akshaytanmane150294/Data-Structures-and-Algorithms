

def minDistance(word1, word2):
    m = len(word1)
    n = len(word2)

    def solve(i, j, word1, word2, dp):
        if (i == len(word1)):
            return n-j          # insertion
        elif (j == len(word2)):
            return m-i          # deletion

        if dp[i][j] != -1:
            return dp[i][j]

        if (word1[i] == word2[j]):
            dp[i][j] = solve(i+1, j+1, word1, word2, dp)
            return dp[i][j]
        else:
            insert = 1+solve(i, j+1, word1, word2, dp)
            delete = 1+solve(i+1, j, word1, word2, dp)
            replace = 1+solve(i+1, j+1, word1, word2, dp)
            dp[i][j] = min({insert, delete, replace})
            return dp[i][j]
    dp = [[-1 for _ in range(501)] for _ in range(501)]
    return solve(0, 0, word1, word2, dp)


word1 = "horse"
word2 = "ros"
print(minDistance(word1, word2))
