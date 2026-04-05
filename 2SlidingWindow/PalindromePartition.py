
def ispalindrome(str,i,j):
    while i < j:
        if str[i] != str[j]:
            return False
        i += 1
        j -= 1
    return True

def solve(str,  i, j):
    if i >= j or ispalindrome(str,i,j):
        return 0
    
    minAns = float('inf')
    
    for k in range(i, j):
        tempans = 1 + solve(str, i, k)+ solve(str, k+1,j)
        if tempans < minAns:
            minAns = tempans
    return minAns

def palindromePartition(str):
    n = len(str)
    i = 0
    j = n-1
    return solve(str,  i, j)
print(palindromePartition("aab"))