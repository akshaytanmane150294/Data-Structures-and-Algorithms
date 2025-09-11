def nextGreaterElement(num1, num2):
    stk = []
    hsh = {}
    for num in num2:
        while stk and stk[-1] < num:
            prevnum = stk.pop()
            hsh[prevnum] = num
        stk.append(num)
    for num in stk:
        hsh[num] = -1
    result = [hsh[num] for num in num1]
    return result


num1 = [4, 1, 2]
num2 = [1, 3, 4, 2]
print(nextGreaterElement(num1, num2))
