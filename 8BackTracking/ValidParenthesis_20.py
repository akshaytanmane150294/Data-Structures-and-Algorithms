
def solve(stk, newString, hsh):
    for ch in newString:
        if ch in hsh:
            if stk and stk[-1] == hsh[ch]:
                stk.pop()
            else:
                return False
        else:
            stk.append(ch)
    return True if not stk else False


def validParenthesis(newString):
    hsh = {')': '(', '}': '{', "]": '['}
    stk = []
    return solve(stk, newString, hsh)


newString = ']'
print(validParenthesis(newString))
