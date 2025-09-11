

def averageArray(n, x):
    arr = []
    if n % 2 == 1:
        arr = [x]
    for i in range(n//2):
        arr = [x-i-1]+arr+[x+i+1]
    return ' '.join(map(str, arr))


print(averageArray(3, 7))
