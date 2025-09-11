

def helpfulMath(string):
    n = len(string)
    arr = []
    arr2 = []
    for i in range(n):
        if i % 2 == 0:
            arr.append(int(string[i]))
        else:
            arr2.append(string[i])
    arr.sort()
    result = ''
    for i in range(len(arr)):
        if arr2:
            val = arr2.pop()
            result += str(arr[i])+val
    return result + str(arr[i])


string = str(input())
print(helpfulMath(string))
