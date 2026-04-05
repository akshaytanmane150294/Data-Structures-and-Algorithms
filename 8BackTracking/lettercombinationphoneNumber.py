

def solve(digit,idx,hsh, res, out):
    if len(digit) == idx:
        res.append("".join(out.copy()))
        return
    
    subletter = hsh[int(digit[idx])]
    
    for char in subletter:
        out.append(char)
        solve(digit, idx+1, hsh, res, out)
        out.pop()
    return res
        

def phoneNumber(digit,hsh):
    res = []
    out = []
    return solve(digit,0, hsh, res, out)

print(phoneNumber("23", {
    2: "abc",
    3: "def",
    4: "ghi",
    5: "jkl",
    6: "mno",
    7: "pqrs",
    8: "tuv",
    9: "wxyz"
}))


        
    