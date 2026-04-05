def numberOfArithmeticSlices( nums) -> int:
            if len(nums) < 3:
                return 0
        
            res = 0
            val = 0
            n = len(nums)
            for i in range(2, n):
                if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                    val = 1 + val
                    res += val
                else:
                    val = 0
            return res
print(numberOfArithmeticSlices( [1,2,3,4]))