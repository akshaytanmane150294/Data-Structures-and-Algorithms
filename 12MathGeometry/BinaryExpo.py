
def binaryExpo(a, b, mod):
    if b == 0:
        return 1
    
    res = binaryExpo(a, b//2, mod)
    
    if b & 1:
        return (a* ((res * res) % mod)) % mod
    else:
        return (res * res) % mod
    
mod = 10**9 + 7
# print(binaryExpo(2, 21, mod))



# Iterative Method

def BinExpo(a, b):
    ans = 1
    mod = 10**9 + 7
    while b > 0:
        if b & 1: # odd
            ans = (ans * a)%mod
        a = (a * a)%mod
        b = b >> 1
    return ans
# print(BinExpo(2, 1024))


# 2 ka Inverse
def BinExpo2Inverse(a, b, m):
    ans = 1
    while b > 0:
        if b & 1: # odd
            ans = (ans * a) % mod
        a = (a * a) % mod
        b = b >> 1
    return ans

m = 10**9 + 7
print(BinExpo2Inverse(12, m-2, m))