
def NextGreaterElement(arr):
    n = len(arr)
    ans = [0]*len(arr)
    stk = []

    for i in range(2*n-1,-1,-1):
        while len(stk) > 0 and arr[stk[-1]] <= arr[i%n]:
            stk.pop()
        
        if not stk:
            ans[i%n]  = -1
        else:
            ans[i%n] = arr[stk[-1]]
        stk.append(i%n)
    return ans 
        
print(NextGreaterElement([1,2,3,4,3]))