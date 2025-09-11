def solve(x, n):

    if n == 0:
        return 1
    if n < 0:
        return solve(1/x, -n)
    if n % 2 == 0:
        return solve(x*x, n//2)
    else:
        return x * solve(x*x, (n-1)//2)

# 2nd Approach


def solve1(x, n):
    # egde cases
    if n == 0:
        return 1
    if x == 0:
        return 0
    if x == 1:
        return 1
    if x == 1 and n % 2 == 0:
        return 1
    if x == 1 and n % 2 != 0:
        return -1

    binaryForm = n
    if n < 0:
        x = 1/x
        binaryForm = -binaryForm
    ans = 1
    while binaryForm > 0:
        if binaryForm % 2 == 1:
            ans *= x
        x *= x
        # /= operator performs floating-point division
        # //= operator performs int division
        binaryForm //= 2
    return ans


x = 2.00000
n = 10
print(solve1(x, n))
