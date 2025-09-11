

def integerRepetation(n):
    memo = {}

    def solve(n, memo):
        if n == 1:
            return 0
        if n in memo:
            return memo[n]

        even = float('inf')
        odd_minus = float('inf')
        odd_plus = float('inf')

        if n % 2 == 0:
            even = 1 + solve(n//2, memo)
        else:
            odd_minus = 1 + solve(n-1, memo)
            odd_plus = 1 + solve(n+1, memo)
        result = min(even, odd_minus, odd_plus)
        memo[n] = result
        return memo[n]
    return solve(n, memo)

# 2 nd approach


def integerRepetation2(n):
    def solve(n, c):
        if n == 1:
            return c
        if n % 2 == 0:
            return solve(n >> 1, c+1)
        else:
            if n == 3 or not ((n >> 1) & 1):
                return solve(n-1, c+1)
            else:
                return solve(n+1, c+1)
    return solve(n, 0)


print(integerRepetation2(8))
