

def reverseStack(arr):
    if len(arr) == 0:
        return 
    val = arr[0]
    arr.pop(0)
    reverseStack(arr)
    arr.append(val)
    return arr

def solve(arr):
    return reverseStack(arr)
print(solve([5,4,3,2,1]))