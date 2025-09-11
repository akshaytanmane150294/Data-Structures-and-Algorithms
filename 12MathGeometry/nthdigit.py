

def nthDigit(n):
    length = 1      # Current digit length
    count = 9       # Number of integers with current digit length
    start = 1       # Starting number of current digit length
    # Find the block where the nth digit is located
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10
    # Find the exact number containing the nth digit
    number = start + (n - 1) // length
    # Find the index of the digit within the number
    digit_index = (n - 1) % length
    # Convert number to string and return the digit
    return int(str(number)[digit_index])


print(nthDigit(30))
