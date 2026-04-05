
def solve(s, idx, k, res):
    if k == 0 or idx == len(s)-1:
        return
    
    # maxIndex = idx
    # # Max index 
    # for i in range(idx+1, len(s)):
    #     if s[i] >= s[maxIndex]:
    #         maxIndex = i
    
    maxNum = max(s[idx+1:])
    
    for i in range(idx+1, len(s)):
        if s[i] > s[idx] and s[i] == maxNum:
            
            # Swaping
            s[idx], s[i] = s[i], s[idx]

            # list of Char is compate in lexicography
            if s > res[0]:
                res[0] = s.copy()

            solve(s, idx+1, k-1, res)

            # Backtracking
            s[idx], s[i] = s[i], s[idx]

    # Horizontal drifting Recurtion
    solve(s, idx+1, k, res)

def maximumSwap(num,k) -> int:
    string = list(str(num))
    res = [string.copy()] #pass by reference # mutable wrapper
    solve(string, 0, k, res)
    
    
    return int(''.join(res[0]))
print(maximumSwap('3435335',3))