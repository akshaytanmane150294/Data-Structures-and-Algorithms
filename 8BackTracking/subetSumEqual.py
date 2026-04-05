

def subsetSumequal(n):
    ## if n is 1 or 2 sum is 
    # sum is odd not possible
    if n <= 2:
        return -1
    
    sum = (n*(n+1))//2
    
    # if sum is odd not possible
    if sum & 1:
        return -1

    v1 = []
    v2 = []
    
    # if n is EVen
    if not (n & 1):
        flag = 1
        start = 1
        last = n
        while start < last:
            if flag:
                v1.append(start)
                v1.append(last)
                flag = 0
            else:
                v2.append(start)
                v2.append(last)
                flag = 1
                
            start += 1
            last -= 1
    else:
        
        rem = sum // 2
        vis = [False] * (n+1)
        
        for i in range (1, n + 1):
            vis[i] = False
            
        vis[0] = True
        for i in range(n, 0, -1):
            if rem > i:
                v1.append(i)
                vis[i] = True
                rem -= i
            else:
                v1.append(rem)
                vis[rem] = True
                break
        for i  in range(1, n+1):
            if not vis[i]:
                v2.append(i)

    print("subset of v1 -",len(v1))
    print(*v1)
    print("subset of v2 - ",len(v2))
    print(*v2)
print(subsetSumequal(7))