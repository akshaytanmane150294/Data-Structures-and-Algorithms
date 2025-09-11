
def solve(idx, s, dictionary, memo):
    if idx >= len(s):
        return 0

    if idx in memo:
        return memo[idx]

    minExtra = len(s)
    currString = ''
    for i in range(idx, len(s)):
        currString += s[i]
        if currString not in dictionary:
            currExtra = len(currString)
        else:
            currExtra = 0
        remainingExtra = solve(i+1, s, dictionary, memo)
        totalExtra = currExtra + remainingExtra
        minExtra = min(minExtra, totalExtra)

    memo[idx] = minExtra
    return minExtra


def minExtraChar(s, dictionary):
    wordSet = set(dictionary)
    memo = {}
    return solve(0, s, wordSet, memo)


print(minExtraChar("leetscode", ["leet", "code", "leetcode"]))
