

def solve(ones, zero, output , res, n):
    if n == 0:
        res.append(output)
        return
    
    op1 = output
    op1 += '1'
    solve(ones+1, zero, op1, res, n-1)
    
    if not output or output[len(output)-1] =='1':
        op2 = output
        op2 += '0'
        solve(ones, zero+1, op2, res, n-1) 
    
    return res
    
    
    
def main(n):
    ones = 0
    zero = 0
    output = ''
    res = []
    return solve(ones, zero, output , res, n)
print(main(3))