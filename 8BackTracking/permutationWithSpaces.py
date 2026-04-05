
def solve(newstring, output, res):
    if len(newstring) == 0:
        res.append(output)
        return
    
    stringop1 = output
    stringop2 = output
    
    stringop1 += " "
    stringop1 += newstring[:1]
    stringop2 += newstring[:1]
    
    solve(newstring[1:], stringop1, res)
    solve(newstring[1:], stringop2, res)
    return res
    

def permutationWithSpaces(string):
    output = string[:1]
    res = []
    return solve(string[1:], output, res)
print(permutationWithSpaces("BBR"))