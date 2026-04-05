
def solve(a,b, memo):
    
    if a == b:
        return True
    
    if len(a) <= 1:
        return False
    
    if (a, b) in memo:
        return memo[(a, b)]
    
    n = len(a)

    for i in range(1, n):
        # Case 1: swap
        if solve(a[:i],b[n-i:], memo) and solve(a[i:],b[:n-i], memo):
            memo[(a, b)] = True
            return memo[(a, b)]
        
        # Case 1: No swap
        if solve(a[:i],b[:i], memo) and solve(a[i:],b[i:],memo):
            memo[(a, b)] = True
            return memo[(a, b)]
        
    memo[(a, b)] = False
    return  memo[(a, b)]
    

def scrambleString(a,b):
    if len(a) != len(b):
        return False
    if len(a) == 0 and  len(b) == 0:
        return True
    return solve(a,b, {})
print(scrambleString("abcde","caebd"))
