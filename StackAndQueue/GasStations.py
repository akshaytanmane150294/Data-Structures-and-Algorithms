
def Gasstations(gas,cost):
    n = len(gas)
    for i in range(n):
        if gas[i] < cost[i]:
            continue
        j = (i+1) % n
        currgas = gas[i]+gas[j] - cost[i]
        while j != i:
            
            if currgas < cost[j]:
                break
            
            costofj = cost[j]
            j = (j+1)%n
            currgas = currgas+ gas[j] - costofj
        if j == i:
            return i
    return -1
print(Gasstations([1,2,3,4,5],[3,4,5,1,2]))

        