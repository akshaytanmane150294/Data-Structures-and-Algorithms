
def longestPalindrome(s):
    hsh = {}
    for val in s:
        hsh[val] = hsh.get(val, 0)+1
        
    count = 0
    odd_found = False

    for key, val in hsh.items():
        if val % 2 == 0:
            count += val
        else:
            count += val - 1
            odd_found = True
            
    if odd_found:
        count += 1
    return count    
    
print(longestPalindrome('abccccdd'))