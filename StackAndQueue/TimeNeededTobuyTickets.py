

def TimeNeedebuyTickets(arr,idx):
    n = len(arr)
    Time = 0
    i = 0
    while arr[idx] > 0:
        if i >= len(arr):
            i = 0
        if arr[i] > 0:
            Time += 1
            arr[i] -= 1    
        i += 1
    return Time
# print(TimeNeedebuyTickets([2,3,2],2))
    

def TimeNeedebuyTickets2(arr,idx):
    newarr = arr[:]
    time = 0
    i = 0
    n = len(arr)
    while True:
        if newarr[i] > 0 :
            newarr[i] -= 1
            time += 1 
            if i == idx and newarr[i] == 0:
                break
        i = (i + 1)%n
    return time
print(TimeNeedebuyTickets2([5,1,1,1],0))