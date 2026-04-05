
            
        
def solve(n, k):
    if n == 1 or k == 1:
        return 0
    
    length = 1 << n-1
    mid = length//2
    
    if k <= mid:
        return solve(n-1, k)
    else:
        return 1 ^ solve(n-1, k-mid)
        

def kthGrammer(n, k):
    return solve(n, k)
print(kthGrammer(3, 2))