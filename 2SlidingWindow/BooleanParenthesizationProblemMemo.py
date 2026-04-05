
def solve(str, i, j, isbool, dp):
    if i > j:
        return 0
    
    if (i, j, isbool) in dp:
        return dp[(i , j, isbool)]
    
    if i == j:
        if isbool:
            return 1 if str[i] == 'T' else 0
        else:
            return 1 if str[i] == 'F' else 0
    
    ans = 0
    mod = 1003
    for k in range(i+1, j, 2):
        leftT = solve(str, i, k-1, True, dp)
        leftF = solve(str, i, k-1, False, dp)
        
        rightT = solve(str, k+1, j, True, dp)
        rightF = solve(str, k+1, j, False, dp)
        
        if str[k] == '&':
            if isbool == True:
                ans = ans + (leftT * rightT)
            else:
                ans = ans + (leftF * rightF) + (leftF * rightT) + (leftT * rightF)
        elif str[k] == '|':
            if isbool == True:
                ans = ans + (leftT * rightT)+ (leftF * rightT) + (leftT * rightF)
            else:
                ans = ans + (leftF * rightF)
        elif str[k] == '^':
            if isbool == True:
                ans = ans + (leftF * rightT) + (leftT * rightF)
            else:
                ans = ans + (leftT * rightT)+ (leftF * rightF) 
                
    dp[(i , j, isbool)] = ans % mod
    return dp[(i , j, isbool)]

def BooleanParenthesizationProblem(str):
    n = len(str)
    i = 0
    j = n-1
    dp = {}
    return solve(str, i, j, True, dp)
print(BooleanParenthesizationProblem("T^T^T^F|F&F^F|T^F^T"))