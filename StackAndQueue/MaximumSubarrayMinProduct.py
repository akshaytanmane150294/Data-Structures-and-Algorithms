

def MaximumSubarrayMinPro(arr):
    MOD = 10**9 + 7
    n = len(arr)
    prefixSum = [0]*n
    prefixSum[0] = arr[0]
    
    for i in range(1,n):
        prefixSum[i] = prefixSum[i-1] + arr[i]
    
    # Next Smaller Right
    right = [-1]*n
    stk = []
    for i in range(n-1,-1,-1):
        while len(stk) > 0 and arr[stk[-1]] >= arr[i]:
            stk.pop()
            
        if not stk:
            right[i] = n
        else:
            right[i] = stk[-1]
        stk.append(i)
    
    while stk:
        stk.pop()
          
    # Next Smaller left
    left = [-1]*n
    stk = []
    for i in range(n):
        while len(stk) > 0 and arr[stk[-1]] >= arr[i]:
            stk.pop()
        
        if not stk:
            left[i] = -1
        else:
            left[i] = stk[-1]
        stk.append(i)
    
    maxProduct = 0
    for i in range(n):
        l = left[i]+1
        r = right[i]-1
        totalSum = prefixSum[r]
        if l > 0:
            totalSum -= prefixSum[l-1]
        maxProduct = max(maxProduct,arr[i] * totalSum)
    return maxProduct % MOD
        
print(MaximumSubarrayMinPro([3,1,5,6,4,2]))