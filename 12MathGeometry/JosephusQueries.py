
def josephusQueries(n,k):
    arr = [i for i in range(1, n+1)]
    ind = 1
    while len(arr) > 1:
        ind = (ind + k-1) % len(arr)
        arr.pop(ind)
    return arr[0]
print(josephusQueries(1337 ,1313))       
    