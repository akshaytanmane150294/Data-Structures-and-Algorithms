
def singledigitInnumber(n):
    
    while n != 0:
        digit = n % 10
        print(digit)
        n = n//10
singledigitInnumber(2345)


def sumdigitInnumber(n):
    digit = 0
    while n != 0:
        digit += n % 10
        print(digit)
        n = n//10
sumdigitInnumber(2345)