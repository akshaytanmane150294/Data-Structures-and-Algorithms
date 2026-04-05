


def nonDecreasingArray(arr):
    n = len(arr)
    prev = arr[0]
    for i in range(n):
        if prev <= arr[i+1]:
            return True
    return False
        
    
print(nonDecreasingArray([4,2,3]))