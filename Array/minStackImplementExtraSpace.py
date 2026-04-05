def getMinstack(sstk):
    if len(sstk) == 0:
        return -1
    return sstk[-1]


def pushStack(val, stk, sstk):
    stk.append(val)
    if len(sstk) == 0 or val <= sstk[-1]:
        sstk.append(val)
        return
    
def popstack(stk, sstk):
    if len(stk) == 0:
        return -1
    ans = stk[-1]
    stk.pop()
    if sstk[-1] == ans:
        sstk.pop()
    return 


def stackImplementExtraSpace(arr):
    n = len(arr)
    stk = []
    sstk = []
    for i in range(n):
        pushStack(arr[i], stk, sstk)
        if i == 4:
            popstack(stk, sstk)
    print(getMinstack(sstk))
            
print(stackImplementExtraSpace([18,19,29,15,15,16]))