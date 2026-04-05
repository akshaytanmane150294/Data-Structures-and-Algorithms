def getConcatenation(nums):
        n = len(nums)
        ans = [0]*(2*n)
        for i in range(len(ans)):
            ans[i] = nums[i%n]
        return ans

# print(getConcatenation([1,3,2,1]))


def shuffle(nums, n):
        m = len(nums)
        ans = [0]*m
        for i in range(0,n):
            ans[2*i] = nums[i]
            ans[2*i+1] = nums[i+n]
        return ans
# print(shuffle([1,2,3,4,4,3,2,1],4))



def findMaxConsecutiveOnes(nums) -> int:
        n = len(nums)-1
        maxCount = 0
        count = 0
        j = 0 
        while j <= n:
            if nums[j] == 1:
                count += 1
            elif nums[j] == 0:
                count = 0
            maxCount = max(count, maxCount)
            j += 1
        return maxCount
# print(findMaxConsecutiveOnes([1,1,0,1,1,1]))


def findErrorNums(nums):
    n = len(nums)
    
    xor_all = 0
    for num in nums:
        xor_all ^= num
        
    for i in range(1, n + 1):
        xor_all ^= i

    # Rightmost set bit
    set_bit = xor_all & -xor_all

    x = 0  # duplicate or missing
    y = 0  # duplicate or missing

    for num in nums:
        if num & set_bit:
            x ^= num
        else:
            y ^= num

    for i in range(1, n + 1):
        if i & set_bit:
            x ^= i
        else:
            y ^= i

    # Check which is duplicate
    if nums.count(x) == 2:
        return [x, y]
    else:
        return [y, x]
print(findErrorNums([1,2,2,4]))