def rotateString(s, goal):
    n = len(s)
    i = 0
    j = 0
    while n > j:
        temp = ""
        if goal == s:
            return True
        temp += s[i]
        s = s[:i] + s[i+1:] + temp
        j += 1
    return False


s = "abcde"
goal = "cdeab"
print(rotateString(s, goal))
