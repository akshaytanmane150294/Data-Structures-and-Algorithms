

def decodeString(strvalue):
    stk = []
    curr_string = ""
    num = 0
    for char in strvalue:
        if char.isdigit():
            num = num*10+int(char)
        elif char == '[':
            stk.append((curr_string, num))
            curr_string = ""
            num = 0
        elif char == ']':
            lst_string, repeat_count = stk.pop()
            curr_string = lst_string + curr_string * repeat_count
        else:
            curr_string += char
    return curr_string


print(decodeString("3[a2[c]]"))
