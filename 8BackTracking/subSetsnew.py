
def solve(nums, output, res):
    if len(nums) == 0:
        res.append(output)
        return 
        
    strinop1 = list(output)
    strinop2 = list(output)
    
    strinop2.append(nums[0])
    
    # nums[1:] = nums.pop(0) pop(0) se original list modify ho jaati hai
    # Jab recursion wapas aata hai, list already change ho chuki hoti hai
    
    solve(nums[1:], strinop1, res)
    solve(nums[1:], strinop2, res)
    return res

def subsets(nums):
    output = []
    res =  []
    return solve(nums, output, res)
print(subsets([1,2,3]))