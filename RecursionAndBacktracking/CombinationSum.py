
def solve(arr,target,idx,ans,combination):
    # Base condition
    if target < 0 or idx >= len(arr):
        return
     
    if target == 0:
        if combination not in ans:
            ans.append(list(combination))
        return
    
    combination.append(arr[idx])
    
    #Single time
    solve(arr,target-arr[idx],idx+1,ans,combination)
    #Multiple times
    solve(arr,target-arr[idx],idx,ans,combination)
    combination.pop()
    #exclude 
    solve(arr,target,idx+1,ans,combination)
    return ans
    
        
    
def candidatesSum(arr,target):
    n = len(arr)
    ans = []
    combination = []
    return solve(arr,target,0,ans,combination)
print(candidatesSum([2,3,5],8))