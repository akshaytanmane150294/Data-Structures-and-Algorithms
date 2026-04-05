
def solve(a,b):
    
    if a == b:
        return True
    
    if len(a) <= 1:
        return False
    
    n = len(a)

    for i in range(1, n):
        # Case 1: swap
        if solve(a[:i],b[n-i:]) and solve(a[i:],b[:n-i]):
            return True
            
        # Case 1: No swap
        if solve(a[:i],b[:i]) and solve(a[i:],b[i:]):
            return True
        
    return  False
    

def scrambleString(a,b):
    if len(a) != len(b):
        return False
    if len(a) == 0 and  len(b) == 0:
        return True
    return solve(a,b)
print(scrambleString("abcde","caebd"))
