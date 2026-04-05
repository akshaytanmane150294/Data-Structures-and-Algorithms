


def palindromeInt(num):
    res = 0
    input = num
    if num < 0:
        return False
    else:
        while num > 0:
            val = num % 10
            num //= 10
            res = res *10 + val
    return res == input
        
print(palindromeInt(-121))