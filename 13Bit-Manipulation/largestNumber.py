def compare(a, b):
    return str(a) + str(b) > str(b) + str(a)

#using insertion sort
def largestNumber(num):
    for i in range(1, len(num)):
        pos = i-1
        curr = num[i]
        while pos >= 0 and not compare(num[pos], curr):
            num[pos+1] = num[pos]
            pos -= 1
        num[pos+1] = curr
    return str(int(''.join(map(str, num))))    
    
print(largestNumber([3,30,34,5,9]))



 


