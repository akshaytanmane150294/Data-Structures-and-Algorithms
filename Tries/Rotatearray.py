

# Time complexity O(n)
# Space comple - O(n)
def rotateArray(nums,k):
    n = len(nums)
    ans = [0]*n
    for i in range(n):
        idx = (i+k) % n
        ans[idx] = nums[i]
    return ans

print(rotateArray([1,2,3,4,5,6,7],3))