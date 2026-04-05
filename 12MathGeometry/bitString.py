

# Binary Exponetial
def bitString(base, n):
    mod = 10**9+7
    ans = 1
    while n > 0:
        if n & 1:
            ans = (ans *  base)% mod
        base = (base * base) % mod
        n = n >> 1
    return ans 
print(bitString(2, 10))