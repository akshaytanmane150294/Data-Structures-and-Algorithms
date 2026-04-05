
def queuereconstrution(arr):
    arr.sort(key=lambda x:(-x[0], x[1]))
    
    res = []
    for val in arr:
        res.insert(val[1],val) #(index,val)
    return res

print(queuereconstrution([[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]]))