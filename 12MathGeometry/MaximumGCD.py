

def maxGCD(n):
    maxCount = 0
    if n % 2 == 0:
        maxCount = n//2
    else:
        maxCount = (n-1)//2
    return maxCount


for _ in range(int(input())):
    n = int(input())
    print(maxGCD(n))
