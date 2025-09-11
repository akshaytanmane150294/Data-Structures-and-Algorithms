
def squareAndPlus(n):
    output = 0
    while n :
        digit = n % 10
        digit = digit ** 2
        output += digit
        n = n // 10
    return output


def isHappy(n):
    visit = set()
    while n not in visit:
        visit.add(n)
        n = squareAndPlus(n)
        if n == 1:
            return True
    return False
print(isHappy(2))