from collections import deque
def insertion(stack,temp):
    if len(stack) == 0 or stack[-1] <= temp:
        stack.append(temp)
        return
    val = stack[-1]
    stack.pop()
    insertion(stack,temp)
    stack.append(val)
    return 
 
def solve(stack):
    if len(stack) == 1:
        return
    temp = stack[-1]
    stack.pop()
    solve(stack)
    insertion(stack, temp)
    return stack


def sortanArray(stack):
    # stack =  deque(arr)   
    return solve(stack)
print(sortanArray([2,3,7,6,4,5,9]))