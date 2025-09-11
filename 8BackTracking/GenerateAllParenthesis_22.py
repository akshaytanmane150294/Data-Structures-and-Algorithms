
def isValid(new_string):
    count = 0
    for i in new_string:
        if i == '(':
            count += 1
        else:
            count -= 1

        if count < 0:
            return False
    return count == 0


def solve(n, result, ans):

    if len(result) == 2*n:
        new_string = "".join(result)
        if isValid(new_string):
            ans.append(new_string)
        return
    result.append("(")
    solve(n, result, ans)
    result.pop()
    result.append(")")
    solve(n, result, ans)
    result.pop()


def generateParenthesis(n):
    result = []
    ans = []
    solve(n, result, ans)
    return ans


n = 3
print(generateParenthesis(n))
