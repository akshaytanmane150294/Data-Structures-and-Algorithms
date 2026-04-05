



def flipStringMonoIncresing(string):
    n = len(string)
    ones = 0
    ans = 0
    for dig in string:
        if dig == '1':
            ones += 1
        elif ones:
            ones -= 1
            ans += 1
    return ans 
# print(flipStringMonoIncresing("00011000"))


def flipStringMonoIncresingprefix(string):
    n = len(string)
    flips = [0]*(n+1)
    ones = 0
    for i in range(n):
        flips[i] += ones
        if string[i] == '1':
            ones += 1
            
    flips[n] = ones
    zeros = 0
    for i in range(n-1,-1,-1):
        if string[i] == '0':
            zeros += 1
        flips[i] += zeros
    return min(flips)
print(flipStringMonoIncresingprefix("00011000"))