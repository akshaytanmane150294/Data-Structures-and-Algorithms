

def integerReplacement(n):
    sum = 0

    def solve(n, sum):
        if n == 1:
            return 0
        while n != 1:
            if n % 2 == 0:
                n //= 2
                sum += 1
            else:
                n = n-1
                sum += 1
        return sum
    return solve(n, sum)


print(integerReplacement(8))
