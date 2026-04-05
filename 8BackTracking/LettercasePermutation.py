


def solve(string, output, res):
    
    if len(string) == 0:
        res.append(output)
        return 
    
    if string[:1].isalpha():
        stringop1 = output
        stringop2 = output
        stringop1 += string[:1].lower()
        stringop2 += string[:1].upper()
        solve(string[1:], stringop1, res)
        solve(string[1:], stringop2, res)
    else:
        stringop1 = output
        stringop1 += string[:1]
        solve(string[1:], stringop1, res)
        
    return res



def lettercasePermutation(string):
    output = ''
    res = []
    
    return solve(string, output, res)
print(lettercasePermutation("a1b2"))