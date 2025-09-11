def isMatch(s, p):
    def solve(s, p):
        if len(p) == 0:
            if len(s) == 0:
                return True
            return False

        first_character_match = False
        if len(s) > 0 and (p[0] == s[0] or p[0] == '.'):
            first_character_match = True

        if len(p) >= 2 and p[1] == '*':
            not_take = solve(s, p[2:])  # pattern ke 2nd index se end
            take = first_character_match and solve(
                s[1:], p)  # string ke 1st index se end
            return not_take or take
        return first_character_match and solve(s[1:], p[1:])
    return solve(s, p)


s = "ab"
p = ".*"
print(isMatch(s, p))

#  "Memoization"


def isMatch(s, p):
    def solve(i, j, s, p):
        if len(p) == j:
            if len(s) == i:
                return True
            return False

        if dp[i][j] != -1:
            return dp[i][j]

        first_char_match = False
        if len(s) > i and (p[j] == s[i] or p[j] == '.'):
            first_char_match = True

        if len(p) > j+1 and p[j+1] == '*':
            not_take = solve(i, j+2, s, p)
            take = first_char_match and solve(i+1, j, s, p)
            dp[i][j] = not_take or take
            return dp[i][j]

        dp[i][j] = first_char_match and solve(i+1, j+1, s, p)
        return dp[i][j]
    dp = [[-1 for _ in range(21)] for _ in range(21)]
    return solve(0, 0, s, p)


s = "ab"
p = ".*"
print(isMatch(s, p))
