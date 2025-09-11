
def isSubsequence(s, t):
    stk = list(map(str, s))
    t = list(map(str, t))
    visit = set()
    idx = 0
    for i in range(len(t)):
        if t[i] in stk:
            if t[i] == stk[0]:
                stk.pop(0)
            else:
                return False
    return True if not stk else False


s = "aec"
t = "abcde"
print(isSubsequence(s, t))
