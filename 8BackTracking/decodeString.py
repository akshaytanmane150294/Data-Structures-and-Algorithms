

def decodeString(s):
    curr_str = ''
    curr_num = 0
    stk = []
    for ch in s:
        if ch.isdigit():
            curr_num = curr_num*10 + int(ch)
        elif ch == '[':
            stk.append((curr_str, curr_num))
            curr_str, curr_num = '', 0
        elif ch == ']':
            prev, num = stk.pop()
            curr_str = prev + curr_str * num
        else:
            curr_str += ch
    return curr_str
print(decodeString("3[a2[c]]"))