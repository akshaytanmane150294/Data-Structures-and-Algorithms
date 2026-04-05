

def solve(i,lastindex,countInv,hsh):
    if i == lastindex:
        return 1
    ans = 0
    for j in range(i+2):
        temp = countInv + (i+1-j)
        if i+1 not in hsh or temp == hsh[i+1]:
            ans += solve(i+1,lastindex,temp,hsh)
    return ans

def countInversion(n,requirement):
    hsh = {key+1:val for key, val in requirement}
    return solve(0,n-1,0,hsh)
print(countInversion(3,[[2,2]]))