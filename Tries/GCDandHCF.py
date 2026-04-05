
# Time Comp - O(min(a,b))
def greatesCommonFactor(a,b):
    gcd = 1
    for i in range(1,min(a,b)):
        if a % i == 0 and b % i== 0:
            gcd = i
    return gcd
# print(greatesCommonFactor(20,28))



def EuclidAlgo(a,b):
    while a  > 0 and b > 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    if a == 0:
        return b
    elif b == 0:
        return a
print(EuclidAlgo(6,12))
        