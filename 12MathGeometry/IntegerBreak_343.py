

def integerBreak(n):
    if n == 2:
        return 1
    if n == 3:
        return 2

    three = n // 3
    remainder = n % 3
    if remainder == 1:
        three -= 1  # remove 3*1
        remainder = 4  # make 2*2 = 4
    elif remainder == 0:
        remainder = 1
    return (3 ** three) * remainder


print(integerBreak(10)
      )
