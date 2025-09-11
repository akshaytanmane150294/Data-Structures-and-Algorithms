def wordBreak(s, wordDict):
    n = len(s)
    st = set()
    for word in wordDict:
        st.add(word)
    dp = [-1 for _ in range(301)]

    def solve(indx, s, wordDict):

        if (indx >= n):
            return True

        # Check if the substring from idx to end is in the set
        if s[indx:] in st:
            return True

        # Try different lengths of the substring
        for l in range(n):
            temp = s[indx:indx+l]
            if temp in st and solve(indx+l, s, wordDict):
                dp[indx] = True
                return dp[indx]
        dp[indx] = False
        return dp[indx]
    return solve(0, s, wordDict)


s = "leetcode"
wordDict = ["leet", "code"]
# s = "catsandog"
# wordDict = ["cats", "dog", "sand", "and", "cat"]
print(wordBreak(s, wordDict))
