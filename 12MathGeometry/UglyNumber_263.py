

def uglyNumber(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    for i in [2, 3, 5]:
        while n % 2 == 0:
            n //= i
    return n == 1


n = 14
print(uglyNumber(n))
