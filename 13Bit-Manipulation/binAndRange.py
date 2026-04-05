
def bitwiseAnd(left,right):
    shift = 0
    while left < right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift

print(bitwiseAnd(5,7))


def xorrangenum(n):
    if n % 4 == 0:
        return n
    elif n % 4 == 1:
        return 1
    elif n % 4 == 2:
        return n + 1
    else:
        return 0
def xorrange(left, right):
    return xorrangenum(right) ^ xorrangenum(left-1)

print(xorrange(5,7))