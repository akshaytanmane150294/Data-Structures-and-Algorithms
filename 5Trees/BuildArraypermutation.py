




def buildarraypermutation(arr):
    n = len(arr)
    
    for i in range(n):
        arr.append(0)
        
    for i in range(n):
        arr[n+i]= arr[arr[i]]
    return arr[n:]
print(buildarraypermutation([0,2,1,5,3,4]))