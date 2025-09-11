
def sortColors(nums):
    """
    Do not return anything, modify nums in-place instead.
    """
    n = len(nums)
    low = 0
    mid = 0
    high = n-1
    while mid <= high:
        if nums[mid] == 0:
            nums[low],nums[mid] = nums[mid],nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid],nums[high] = nums[high],nums[mid]
            high -= 1    
    return nums
    
# print(sortColors([2,0,1]) ) 


###############################
def sortColorstwo(nums):
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        count1 = 0
        count2 = 0
        count3 = 0
        for i in range(n):
            if nums[i] == 0:
                count1 += 1

            elif nums[i] == 1:
                count2 += 1
            else:
                count3 += 1
        idx = 0
        for i in range(count1):
            nums[idx] = 0
            idx += 1
        for i in range(count2):
            nums[idx] = 1
            idx += 1
        for i in range(count3):
            nums[idx] = 2
            idx += 1
        return nums
print(sortColorstwo([2,0,2,1,1,0]))