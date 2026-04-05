

def BinaryNumber(num):
    if num == 0:
        return "0"
    binary = ""
    
    while num >0:
        binary = str(num%2) + binary
        num //= 2
    return binary

# print(BinaryNumber(9))


def BinaryNumberUsingand(n):
    if n == 0:
        return "0"
    binary = ''
    while n > 0:
        bit = n & 1
        binary = str(bit) + binary
        n = n >> 1
    return binary

print(BinaryNumberUsingand(9))