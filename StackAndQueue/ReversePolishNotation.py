def solve(val1, val2, operator):
    if operator == '*':
        return val1 * val2
    elif operator == '/':
        return val1 // val2
    elif operator == '+':
        return val1 + val2
    elif operator == '-':
        return val1 - val2
    
def evalRPN(tokens) -> int:
        stk = []
        for i in range(len(tokens)):
            if len(stk) == 0 or tokens[i].isdigit():
                stk.append(int(tokens[i]))
            elif len(stk) > 0 and not tokens[i].isdigit():
                count = 1
                while count:
                    val1 =  stk.pop()
                    val2 =  stk.pop()
                    res = solve(val2, val1, tokens[i])
                    stk.append(res)
                    count -= 1
        return int(stk[0])
print(evalRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))