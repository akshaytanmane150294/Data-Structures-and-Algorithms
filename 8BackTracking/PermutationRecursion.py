
def solve(string, output, res):
    if len(string) == 0:
        res.append(output)
        return
    
    hsh = set()
    for i in range(len(string)):
        if string[i] not in hsh:
            hsh.add(string[i])
            
            newip = string[:i] + string[i+1:]
            newop = output + string[i]
            
            solve(newip, newop, res)
    return res
        
def permutationRecurtion(string):
    res = []
    output = ''
    return solve(string, output, res)

print(permutationRecurtion("aab"))