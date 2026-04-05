


def nextGreaterright(arr):
    n = len(arr)
    res = [-1]*n
    
    for i in range(n-1):
        for j in range(i+1,n):
            if arr[j] > arr[i]:
                res[i] = arr[j]
                break
    
    prefixSum = [0]*n
    prefixSum[0] = res[0]
    
    for i in range(1, n):
        prefixSum[i] = prefixSum[i-1] + res[i]
    
    suffixsum = [0]*n
    suffixsum[len(prefixSum)-1] = prefixSum[len(prefixSum)-1]
    
    for i in range(n-2,-1,-1):
        suffixsum[i] =  suffixsum[i+1] + prefixSum[i]
    
# Time comp = o(n^2)

# print(nextGreaterright([1,3,0,0,1,2,4])) 

def NGE_right(arr):
    n = len(arr)
    stk = []
    res = []
    for i in range(n-1,-1,-1):
        if len(stk) == 0:
            res.append(-1)
        elif len(stk) > 0 and stk[-1] > arr[i]:
            # stack ka top bda dalo hai answer
            res.append(stk[-1])
        elif len(stk) > 0 and stk[-1] <= arr[i]:
            # stack ka top chhota nikalo stk se jb tak bda nhi milta
            while len(stk) > 0 and stk[-1] <= arr[i]:
                stk.pop(-1)
                
            if len(stk) == 0:
                res.append(-1)
            else:
                res.append(stk[-1])
        stk.append(arr[i])
    res.reverse()
    return res   
# print(NGE_right([1,3,0,0,1,2,4]))



def nextGreaterLeft(arr):
    n = len(arr)
    res = [1]*n
    
    for i in range(n):
        for j in range(i-1, -1,-1):
            if arr[j] <= arr[i]:
                res[i] += 1
            else:
                break
    return res
print(nextGreaterLeft([100,80,60,70,60,75,85]))

def NGE_left(arr):
    n = len(arr)
    stk = []
    res = []
    for i in range(n):
        if len(stk) == 0:
            res.append(-1)
        elif len(stk) > 0 and stk[-1] > arr[i]:
            # stack ka top bda dalo hai answer
            res.append(stk[-1])
        elif len(stk) > 0 and stk[-1] <= arr[i]:
            # stack ka top chhota nikalo stk se jb tak bda nhi milta
            while len(stk) > 0 and stk[-1] <= arr[i]:
                stk.pop(-1)
                
            if len(stk) == 0:
                res.append(-1)
            else:
                res.append(stk[-1])
        stk.append(arr[i])
    return res   
# print(NGE_left([1,3,0,0,1,2,4]))

def nextSmallerright(arr):
    n = len(arr)
    res = [-1]*n
    
    for i in range(n-1):
        for j in range(i+1,n):
            if arr[j] < arr[i]:
                res[i] = arr[j]
                break
    return res
# print(nextSmallerright([4,5,2,10,8]))


def nextSmallerleft(arr):
    n = len(arr)
    res = [-1]*n
    for i in range(n):
        for j in range(i-1,-1,-1):
            if arr[j] < arr[i]:
                res[i] = arr[j]
                break
    return res
# print(nextSmallerleft([4,5,2,10,8]))