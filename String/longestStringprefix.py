

def longestStringPrefix(strings):
    ans = ""
    n = len(strings)
    # first string me har char iterate
    for i in range(len(strings[0])):
        char = strings[0][i]
        bool = True
        for j in range(1,n):
            if i >= len(strings[j]) or char != strings[j][i]:
                bool = False
                break
            
        if bool == False:
            break
        else:
            ans += char
    return ans
        

print(longestStringPrefix(["ab", "a"]))
    