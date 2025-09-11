def nextGreaterElement(num2):
    stk = []
    hsh = [0]*len(num2)
    for i in range(len(num2)-1, -1, -1):
        while stk and stk[-1] >= num2[i]:
            stk.pop()
        if not stk:
            hsh[i] = -1
        else:
            hsh[i] = stk[-1]
        stk.append(i)
    return hsh


num2 = [2, 1, 5, 6, 2, 3]
print(nextGreaterElement(num2))
