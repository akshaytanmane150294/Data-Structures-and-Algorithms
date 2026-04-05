

def nextterm(prev):
    curr = ''
    count = 1
    for i in range(1, len(prev)):
        # Keep Counting while same
        if prev[i] == prev[i-1]:
            count += 1
        else:
            # not same val count 1
            curr += str(count) + prev[i-1]
            count = 1
            
    # Append the last character's count and the
    # last character
    curr += str(count) + prev[-1]
    return curr

def CountSay(n):
    # Base condition
    if n == 1:
        return '1'
    
    # Recursively get the previous term
    prev = CountSay(n-1)
    # Get the n-th term using (n-1)th
    return nextterm(prev)
            
print(CountSay(5))

