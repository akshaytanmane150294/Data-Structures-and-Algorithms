def solve(arr,n,i):
    largest = i
    leftchild = 2*i + 1
    rightchild = 2*i + 2
    
    if leftchild < n and arr[leftchild] > arr[largest]:
        largest = leftchild
    
    if rightchild < n and arr[rightchild] > arr[largest]:
        largest = rightchild
    
    if largest != i :
        arr[i],arr[largest] = arr[largest],arr[i]
        solve(arr,n,largest)

def heapsort(arr):
    n =  len(arr)
    
    # non-leaf node loop # making Maxheap
    for i in range(n//2-1, -1, -1):
        solve(arr,n,i)
        
    for i in range(n-1, 0,-1):
        # Swap big element to last element
        arr[0], arr[i] = arr[i],arr[0]
        solve(arr,i,0)
    
print(heapsort([4, 10, 3, 5, 1]))