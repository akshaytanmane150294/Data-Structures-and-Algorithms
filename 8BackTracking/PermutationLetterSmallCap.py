
def solve(string, output, res):
    if len(string) == 0:
        res.append(output)
        return 
    
    stringop1 = output
    stringop2 = output
    
    stringop1 += string[:1].lower()
    stringop2 += string[:1].upper()
    
    solve(string[1:], stringop1, res)
    solve(string[1:], stringop2, res)
    return res
    

def permutationSmallCap(string):
    res = []
    output = ''
    return solve(string,output,res)
print(permutationSmallCap("ab"))