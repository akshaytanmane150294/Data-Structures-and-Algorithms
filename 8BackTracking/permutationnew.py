
def solve(nums, output, res):
    if len(nums) == 0:
        res.append(output)
        return
    
    newoutput1 = list(output)
    newoutput2 = list(output)
    
    newoutput2.append(nums[:1])
    
    solve(nums[1:], newoutput1, res)
    solve(nums[1:], newoutput2, res)
    return res


def permutationnew(nums):
    res = []
    output= []
    return solve(nums, output, res)
print(permutationnew([1,2,3]))