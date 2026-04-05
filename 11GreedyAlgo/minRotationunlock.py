
def minRotationunlockLock(R, D):
    ans = 0
    while R:
        first = R%10
        second = D%10
        R //= 10
        D //= 10
        ans += min(abs(first-second), 10-abs(first-second))
    return ans
print(minRotationunlockLock(3658,9240))