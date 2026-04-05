from math import gcd

# When M is prime number M = 10**9+7
def binaryExpo(a, b, m):
    a %= m
    ans = 1
    while b > 0:
        if b & 1:
            ans = (ans * a) % m
        a = (a * a)%m
        b = b >> 1
    return ans 

def superPow(a, b, m):
    phi = 1140 # phi(1137) = 1140
    
    bmod = 0
    for val in b:
        bmod = (bmod * 10 + val) % phi
    
    if gcd(a, m) != 1 and bmod == 0:
        bmod += phi
    return binaryExpo(a, bmod, m)
print(superPow(1, [4,3,3,8,5,2], 1337))