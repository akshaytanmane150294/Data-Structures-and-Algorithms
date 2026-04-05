
def fractionToDecimal(numerator: int, denominator: int) -> str:
    if numerator == 0:
        return '0'
    
    result = []
    
    # Handle negative sign
    if (numerator < 0) ^ (denominator < 0):  # XOR for different signs
        result.append('-')
    
    # Work with absolute values
    n, d = abs(numerator), abs(denominator)
    
    # Add integer part
    result.append(str(n // d))
    remainder = n % d
    
    # If no remainder, we're done
    if remainder == 0:
        return ''.join(result)
    
    # Handle decimal part
    result.append('.')
    remainder_map = {}  # remainder -> position in result
    
    while remainder != 0 and remainder not in remainder_map:
        remainder_map[remainder] = len(result)
        remainder *= 10
        result.append(str(remainder // d))
        remainder %= d
    
    # If we found a cycle
    if remainder in remainder_map:
        index = remainder_map[remainder]
        result.insert(index, '(')
        result.append(')')
    
    return ''.join(result)
print(fractionToDecimal(4,333))