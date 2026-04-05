def solve(arr, out, ans):
    if len(arr) == 0:
        ans.append(out)
        return
    
    hsh = set()
    for i in range(len(arr)):
        if arr[i] not in hsh:
            hsh.add(arr[i])
            newip = arr[:i] + arr[i+1:]
            newout = out + arr[i]
            solve(newip, newout, ans)
    return ans
        
def permutationSeq(n):
    arr = 'abc'
    out = ''
    ans = []
    return solve(arr, out, ans)
print(permutationSeq(3))



# def solve(arr, n, k, out, ans):
#     if len(ans) == k:
#         return
    
#     if len(out) == n and len(out) == len(arr):
#         ans.append(out.copy())
#         return
     
#     for i in range(len(arr)):
#         if arr[i] not in out:
#             out.append(arr[i])
#             solve(arr,n,k,out,ans)
#             out.pop()
#     return ans
        
# def permutationSeq(n, k):
#     arr = []
#     for i in range(1, n+1):
#         arr.append(i)
#     out = []
#     ans = []
#     res = solve(arr, n, k, out, ans)
#     return ''.join(map(str,res[k-1]))
# print(permutationSeq(3, 3))

################ BackTracking ################
def solve(arr, idx, n, k, ans):
    if len(ans) == k:
        return
    
    if idx == len(arr)-1:
        ans.append(arr.copy())
        return
    
    hsh = set()
    for i in range(idx, len(arr)):
        if arr[i] not in hsh:
            hsh.add(arr[i])
            
            arr[i],arr[idx] = arr[idx], arr[i]
            solve(arr, idx+1, n,k,ans)
            arr[idx],arr[i] = arr[i], arr[idx]
    return ans
        
def permutationSeq(n, k):
    arr = []
    for i in range(1, n+1):
        arr.append(i)
    
    ans = []
    res = solve(arr, 0, n, k, ans)
    return ''.join(map(str,res[k-1]))

print(permutationSeq(4,9))


############## Index Number System ############
def factorial(n, temp):
    temp[0] = 1
    for i in range(1, n):
        temp[i] = i * temp[i-1]
    return temp

def permutationNumbersystem(n, k):
    temp = [0]*n
    res = factorial(n, temp)
    
    nums = list(range(1, n+1))
    k -= 1
    ans = []
    while n:
        fact = res[n-1]

        idx = k // fact
        ans.append(nums[idx])
        nums.pop(idx)
        
        k %= fact
        n -= 1
        
    return ''.join(map(str, ans))
       
   

# print(permutationNumbersystem(4, 9))