def subarraySum(nums,k):
        count = 0
        prefix_sum = 0
        seen = {0:1}
        for num in nums:
            prefix_sum += num
            if prefix_sum - k in seen:
                count += seen[prefix_sum -k]
            seen[prefix_sum] = seen.get(prefix_sum,0)+1
        return count   
# print(subarraySum([-1,-1,1],0))

def subarraysum(nums,k):
    
    n = len(nums)
    presum = n*[0]
    presum[0] = nums[0]
    for i in range(1, n):
        presum[i] = presum[i-1] + nums[i]
        
    hsh = {}
    count = 0
    for j in range(n):
        if presum[j] == k:
            count += 1
            
        val = presum[j] - k
        if val in hsh:
            count += hsh[val] 
             
        hsh[presum[j]] = hsh.get(presum[j], 0)+1
    return count
print(subarraysum([1,2,3],3)) 