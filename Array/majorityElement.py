"""Agar aapko majority element nikalna hai (jo n/2 se zyada baar aata ho), 
toh Boyer-Moore Voting Algorithm ka use karna best hota hai."""

def majorityElement(nums):
    n = len(nums)
    count = 0
    candidate = None
    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num==candidate else -1)
    return candidate


print(majorityElement([3,2,3,4,2,4,5,3,2,4,3]))

class Solution:
    def majorityElement(self, nums) -> int:
        
        
        nums.sort()
        freq = 1
        ans = nums[0]
        n = len(nums)
        for i in range(1,n):

            if nums[i-1] == nums[i]:
                freq += 1
                ans = nums[i]
            else:
                freq = 1
                ans = nums[i]

            if freq > n//2:
                return ans
        return ans



class Solution:
    def majorityElement(self, nums) -> int:
        n = len(nums)
        left = 0
        right = n-1
       
        def arraymid(nums,left,right):
            if left == right:
                return nums[left]

            mid = (left+right)//2

            leftside = arraymid(nums,left,mid)
            rightside = arraymid(nums,mid+1,right)
            
            if leftside == rightside:
                return leftside
            
            count1 = 0
            for i in range(left ,right+1):
                if nums[i] == leftside:
                    count1 += 1
                
            count2 = 0
            for i in range(left,right+1):
                if nums[i] == rightside:
                    count2 += 1
            
            return leftside if count1 > count2 else rightside
        return arraymid(nums,left,right)