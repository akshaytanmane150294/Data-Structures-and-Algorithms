




def solve(ops, n, idx, stk):
    if n == idx:
        return
    
    if ops[idx] == "+":
        newRecord = int(stk[len(stk)-1]) + int(stk[len(stk)-2])
        stk.append(str(newRecord))
        
    elif ops[idx] == "C":
        stk.pop()
        
    elif ops[idx] == "D":
        newRecord = 2 * int(stk[len(stk)-1])
        stk.append(str(newRecord))
        
    elif ops[idx] not in ['+','C',"D"]:
        stk.append(ops[idx])
        
    solve(ops, n, idx+1, stk)
    return stk

def calPoints(ops) -> int:
    n = len(ops)
    stk = []
    out = solve(ops, n, 0, stk)
    sum = 0
    for val in out:
        sum += int(val)
    return sum
print(calPoints(["5","-2","4","C","D","9","+","+"]))