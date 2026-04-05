# In-Place but TC o(n2)
def rotateArray(arr, k):
    n = len(arr)
    j = 0
    while j < k:
        val = arr[len(arr)-1]
        for i in range(n-2,-1,-1):
            arr[i+1] = arr[i]
        arr[i] = val    
        j += 1
    return arr

# print(rotateArray([1,2,3,4,5,6,7],3))



def rotateArraysecond(arr, k):
    n = len(arr)
    k %= n
    count = 0
    i = 0
    while count < n:
        curr = i  #0
        prev = arr[i] #1
        
        while True:
            idx = (curr+k)%n # 3 
            arr[idx], prev = prev, arr[idx] # [1,2,3,1,5,6,7]
            curr = idx # 3
            count += 1 # 1
            
            if i == curr: #3
                break
        i += 1 
    return arr
    
print(rotateArraysecond([1,2,3,4,5,6,7],3))