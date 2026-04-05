

def solve(arr,idx,target,ans,combination):
    
    if target == 0:
        if combination not in ans:
            ans.append(list(combination))
        return
    
    # Because of this loop idx out of bound nhi jayega 
    # Duplicate skip 
    for i in range(idx,len(arr)):
         
        if i > idx and arr[i] == arr[i-1]:
            continue 
        
        if arr[i] > target:
            break
        
        combination.append(arr[i])
        
        # Single time
        solve(arr,i+1,target-arr[i],ans,combination)
        
        combination.pop()
        #Exclustion nhi likhne ki jrut hai kuki for loop hai
        # solve(arr,i+1,target,ans,combination)
    return ans
    
def combinationSum2(arr,target):
    ans = []
    combination = []
    arr.sort()
    return solve(arr,0,target,ans,combination)
print(combinationSum2([2,5,2,1,2],5))