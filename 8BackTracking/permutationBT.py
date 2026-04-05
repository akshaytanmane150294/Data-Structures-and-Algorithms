


def solve(string, idx, res):
    if idx == len(string)-1:
        res.append(''.join(string))
        return
     
    hsh = set()
    for i in range(idx, len(string)):
        # check Duplicate 
        if string[i] not in hsh:
            hsh.add(string[i])
            
            # swapping
            temp = string[idx]
            string[idx] = string[i] 
            string[i] = temp
            
            solve(string, idx+1, res)
            
            temp = string[idx]
            string[idx] = string[i] 
            string[i] = temp
            
    return res
            
def permutationBT(string):
    res = []
    newstring = list(string)
    return solve(newstring, 0, res)

print(permutationBT('abc'))