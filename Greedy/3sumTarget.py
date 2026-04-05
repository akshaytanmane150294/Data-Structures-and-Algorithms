

def threeSumClosest(nums, target: int) -> int:
        nums.sort()
        n = len(nums)
        closest = nums[0]+nums[1]+nums[2]
        
        # hamesha 3 element chahiye 0, 1, 2
        for i in range(n-2):
            l = i+1
            r = n-1
            
            while l < r:
                curr = nums[i] + nums[l] + nums[r]
                if abs(curr - target) < abs(closest - target):
                    closest = curr
                    
                if curr < target:
                    l += 1
                elif curr > target:
                    r -= 1
                else:
                    return curr
        return closest
print(threeSumClosest([4,0,5,-5,3,3,0,-4,-5],-2))      