



def consecutiveSmallerelement(arr):
    n = len(arr)
    stack = []
    output = []
    
    for i in range(n):
        if len(stack) == 0:
            output.append(-1)
        elif len(stack) > 0 and stack[-1][0] > arr[i]:
            output.append(stack[-1][1])
        elif len(stack) > 0 and stack[-1][0] <= arr[i]:
            while len(stack) > 0 and stack[-1][0] <= arr[i]:
                stack.pop()
            if len(stack) == 0:
                output.append(-1)
            else:
                output.append(stack[-1][1])
        stack.append((arr[i], i))
    ans =  i - output[i]
    return ans
print(consecutiveSmallerelement([100,80,60,70,60,75,85]))
        