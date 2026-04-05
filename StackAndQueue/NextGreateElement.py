


def nextGreaterElement(arr):
    n = len(arr)
    ans = [0]*n
    stk = []
    
    for i in range(n-1,-1,-1):
        while len(stk) > 0 and stk[-1] <= arr[i]:
            stk.pop()
        if not stk:
            ans[i] = -1
        else:
            ans[i] = stk[-1]
        stk.append(arr[i])
    return ans
# print(nextGreaterElement([6,8,0,1,3]))



# Next Greater Element 
def nextGreaterElementtwoArray(nums1,nums2):
    hsh = dict()
    stk = []
    ans = []
    n = len(nums2)
    for i in range(n-1,-1,-1):
        while len(stk) > 0 and stk[-1] <= nums2[i]:
            stk.pop()
        if not stk:
            hsh[nums2[i]] = -1
        else:
            hsh[nums2[i]] = stk[-1]
        stk.append(nums2[i])
    for val in nums1:
        ans.append(hsh[val])
    return ans
print(nextGreaterElementtwoArray([4,1,2],[1,3,4,2]))