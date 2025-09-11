

def numberTobinary(n):
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        binary += str(n % 2)
        n //= 2
    return binary


print(numberTobinary(5))
