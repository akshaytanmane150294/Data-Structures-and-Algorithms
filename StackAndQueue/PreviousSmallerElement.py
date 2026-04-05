


def PreviousSmallerElement(arr):
    n = len(arr)
    
    stk = []
    ans = [0]*n
    for i in range(n):
        while len(stk) > 0 and stk[-1] >= arr[i]:
            stk.pop()
        if not stk:
            ans[i] = -1
        else:
            ans[i] = stk[-1]
        stk.append(arr[i])
    return ans
print(PreviousSmallerElement([3,1,0,8,6]))
    