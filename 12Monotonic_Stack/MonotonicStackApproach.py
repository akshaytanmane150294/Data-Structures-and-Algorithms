
def StackSort(arrA, n):
    last = 0
    stk = []
    for num in arrA:
        while stk and stk[-1] < num:
            last = stk.pop()
        if num < last:
            # This Array contain 231 pattern means A[i]<A[j]<A[k]
            return False
        stk.append(num)
    return True


arrA = [1, 2, 4, 3]
n = 4
print("yes" if StackSort(arrA, n) else "NO")
