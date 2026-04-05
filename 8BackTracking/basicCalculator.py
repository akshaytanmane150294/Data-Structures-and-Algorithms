


def baiscCalculator(s):
    
    stk = []
    num = 0
    sign = "+"
    for i, ch in enumerate(s):
        if ch.isdigit():
            num = num * 10 + int(ch)
        
        if ch in '-+*/' or i == len(s)-1:
            if sign == '+':
                stk.append(num)
            elif sign == '-':
                stk.append(-num)
            elif sign == '*':
                stk.append(stk.pop()*num)
            elif sign == '/':
                stk.append(int(stk.pop()/num))
            sign = ch
            num = 0
    return sum(stk)
print(baiscCalculator("3+5/2"))