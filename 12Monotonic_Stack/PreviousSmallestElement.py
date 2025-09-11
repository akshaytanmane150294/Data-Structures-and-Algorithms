def nextGreaterElement(num2):
    stk = []
    hsh = [0]*len(num2)
    for i in range(len(num2)):
        while stk and num2[stk[-1]] >= num2[i]:
            stk.pop()
        if not stk:
            hsh[i] = -1
        else:
            hsh[i] = num2[stk[-1]]
        stk.append(i)
    return hsh


num2 = [4, 5, 2, 10, 8]
print(nextGreaterElement(num2))
