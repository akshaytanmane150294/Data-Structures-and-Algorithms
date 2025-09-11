# def climbStairs(n):
#     one, two = 1, 1
#     for i in range(n-1):
#         temp = one
#         one = one + two
#         two = temp
#     return one


# print(climbStairs(5))

"""
Using Dynamic Programming

"""


def climbStairs(n):
    dp = [-1 for _ in range(n+1)]

    def climb(n, dp):
        # There is checking value in dp array
        if dp[n] != -1:
            return dp[n]
        # There is camparison with n input
        if n <= 2:
            dp[n] = n
            return dp[n]
        dp[n] = climb(n-1, dp) + climb(n-2, dp)
        return dp[n]
    return climb(n, dp)


print(climbStairs(4))
