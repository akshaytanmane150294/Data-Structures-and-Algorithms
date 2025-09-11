

def permutain_lexicographical(nums):
    n = len(nums)
    pivot = -1
     # Step 1: Find the pivot - the first number from right that is smaller than its next number
    i = n-2
    while i >= 0 :
        if nums[i] < nums[i+1]:
            pivot = i
            break
        i -= 1
        
    # If no pivot found, that means the array is in descending order
    if pivot == -1:
        nums.reverse()
        return nums
    
    # Step 2: Find the number just larger than the pivot from the right side
    i = n-1
    while i > pivot:
        if nums[i] > nums[pivot]:
            nums[i], nums[pivot] = nums[pivot],nums[i]
            break 
        i -= 1
    
    # Step 3: Reverse the suffix starting right after pivot to the end
    i = pivot+1
    j = n-1
    while i <= j:
        nums[i], nums[j] = nums[j],nums[i]
        i += 1
        j -= 1
    return nums
print(permutain_lexicographical([1,2,3]))
    
        