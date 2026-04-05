
def printNumber(n):
    if n == 1:
        print(n)
        return
    print(n)
    printNumber(n-1)
printNumber(5)