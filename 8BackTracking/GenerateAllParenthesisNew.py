
def solve(open, close, output, res):
    if open == 0 and close == 0:
        res.append(output)
        return
    
    if open != 0:
        op1 = output
        op1 += '('
        solve(open-1, close, op1, res)
    
    if close > open:
        op2 = output
        op2 += ')'
        solve(open, close-1, op2, res)
    
    return res


def balancedParenthesis(n):
    res = []
    output = ''
    close = n
    open = n
    return solve(open, close, output, res)
print(balancedParenthesis(3))
