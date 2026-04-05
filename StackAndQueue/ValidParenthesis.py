
def ValidParenthesis(string):
    stk = []
    for ch in string:
        if len(stk) == 0 or ch == '(' or ch == '[' or ch == '{':
            stk.append(ch)
            continue
        if ch == ')':
            if stk[-1] == "(":
                stk.pop()
            else:
                return False
        elif ch == '}':
            if stk[-1] == '{':
                stk.pop()
            else:
                return False
        elif ch == ']':
            if stk[-1] == '[':
                stk.pop()
            else:
                return False
    return True if not stk else  False
# print(ValidParenthesis('['))

def ValidParenthesisApproach2(string):
    stk = []
    hsh = {'(':')','[':']','{':'}'}
    for ch in string:
        if len(stk) == 0 or ch == '(' or ch == '[' or ch == '{':
            stk.append(hsh[ch])
        elif ch == stk[-1]:
            stk.pop()
    return True if not stk else False
print(ValidParenthesisApproach2("([])"))