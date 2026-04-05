

def solve(ones,zeros,output,res, n):
    if n == 0:
        res.append(output)
        return
        
    op1 = output
    op1 += '1'
    solve(ones+1, zeros, op1, res, n-1)
    
    if ones > zeros:
        op2 = output
        op2 += '0'
        solve(ones, zeros+1, op2, res, n-1)
        
    return res

def moreOnesthanzeros(n):
    ones = 0
    zeros = 0
    res = []
    output = ''
    return solve(ones,zeros,output,res, n)
print(moreOnesthanzeros(2))