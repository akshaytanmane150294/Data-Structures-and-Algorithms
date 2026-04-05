# Iterative Method
def BinaryMultiplication(a, b):
    ans = 0
    mod = 10**18 + 7
    while b > 0:
        if b & 1:
            ans = (ans + a) % mod
        a = (a + a) %mod
        b = b >> 1
    return ans
    
def BinExpo(a, b):
    ans = 1
    while b > 0:
        if b & 1: # odd
            ans = BinaryMultiplication(ans, a)
        a = BinaryMultiplication(a, a)
        b = b >> 1
    return ans
print(BinExpo(2, 1024))

     