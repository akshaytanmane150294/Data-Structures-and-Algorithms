# def binaryExpo(a , b, mod):
#     ans = 1
#     while b > 0:
#         if b & 1: # odd
#             ans = (ans * a) % mod
#         a = (a * a) % mod
#         b = b >> 1
#     return ans


# def numfatorial(n, m):
#     # precomputing factorial
#     fact = [0]*n
#     fact[0] = 1
#     for i in range(1, n):
#             fact[i] = (fact[i-1] * i) % m 
#     return fact

# def mainCombination(k, r, q):
#     n = 10**6
#     m = 10**9+7
#     ans = 0
#     factorial = numfatorial(n, m)
#     ans = factorial[k]
#     deno = (factorial[k-r] * factorial[r]) % m
#     ans = ans * binaryExpo(deno, m-2, m)
#     return ans
# print(mainCombination(5, 2, 1))




MOD = 10**9 + 7
MAXN = 10**6

def binaryExpo(a, b, mod):
    ans = 1
    while b > 0:
        if b & 1:
            ans = (ans * a) % mod
        a = (a * a) % mod
        b >>= 1
    return ans

# Precompute factorials
fact = [1] * (MAXN + 1)
for i in range(1, MAXN + 1):
    fact[i] = fact[i-1] * i % MOD

# Precompute inverse factorials
invFact = [1] * (MAXN + 1)
invFact[MAXN] = binaryExpo(fact[MAXN], MOD-2, MOD)

for i in range(MAXN, 0, -1):
    invFact[i-1] = invFact[i] * i % MOD

def nCr(n, r):
    if r < 0 or r > n:
        return 0
    return fact[n] * invFact[r] % MOD * invFact[n-r] % MOD
print(nCr(10, 3))