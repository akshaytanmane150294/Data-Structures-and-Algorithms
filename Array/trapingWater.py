
# auxilury space o(n)
def trapingWater(arr):
    n = len(arr)
    water = 0
    leftmax = [0]*n
    leftmax[0] = arr[0]
    for i in range(1,n):
        leftmax[i] = max(leftmax[i-1] , arr[i])
        
    rightmax = [0] * n
    rightmax[n-1] = arr[n-1]
    for i in range(n-2,-1,-1):
        rightmax[i] = max(rightmax[i+1], arr[i])
    
    for i in range(n):
        water += min(leftmax[i],rightmax[i]) - arr[i]
    return water
#  print(trapingWater([4,2,0,3,2,5]))

# space 0(1)
def trapingWater2(arr):
    n = len(arr)
    leftmax = 0
    rightmax = 0
    i = 0
    j = n-1
    ans = 0
    while i < j:
        leftmax = max(leftmax, arr[i])
        rightmax = max(rightmax, arr[j])
        if leftmax < rightmax:
            ans += leftmax - arr[i]
            i += 1
        else:
            ans += rightmax - arr[i]
            j -= 1
    return ans
print(trapingWater2([4,2,0,3,2,5]))