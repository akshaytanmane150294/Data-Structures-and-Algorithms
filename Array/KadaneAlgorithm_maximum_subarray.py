def maxSubArray(arr):
    n = len(arr)
    maxCount = float('-inf')
    currsum = 0
    for i in range(n):
        if currsum < 0:
            currsum = 0
        currsum += arr[i]
        maxCount = max(maxCount,currsum)
            
    return maxCount
# print(maxSubArray([5,4,-1,7,8]))




# divide and Conquer
def maxCrossingSum(arr, left, mid, right):
    
    leftsum = float('-inf')
    currSum = 0
    for i in range(mid,left-1,-1):
        currSum += arr[i]
        leftsum = max(leftsum,currSum)
        
    rightSum = float('-inf')
    currSum = 0 
    for i in range(mid+1,right+1):
        currSum += arr[i]
        rightSum = max(rightSum,currSum)
        
    return rightSum+leftsum
    

def maxSubArrayDivide(arr,left,right):
    if left == right:
        return arr[left]
    mid = (left+right)//2
    maxleft = maxSubArrayDivide(arr,left,mid)
    maxright = maxSubArrayDivide(arr,mid+1,right)
    maxcrossSum = maxCrossingSum(arr, left, mid, right)
    return max(maxleft,maxright,maxcrossSum)

def divideAndConquer(arr):
    n = len(arr)
    return maxSubArrayDivide(arr,0,n-1)

print(divideAndConquer([5,4,-1,7,8]))