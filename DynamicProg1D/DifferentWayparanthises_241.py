

def differentwayParanthesis(expr):
    res = []
    for i in range(len(expr)):
        opr = expr[i]
        if opr == '+' or opr == '-' or opr == '*':
            substr1 = expr[0:i]
            substr2 = expr[i+1:]
            s1 = differentwayParanthesis(substr1)
            s2 = differentwayParanthesis(substr2)
            for i in s1:
                for j in s2:
                    if opr == "*":
                        res.append(int(i)*int(j))
                    if opr == "+":
                        res.append(int(i)+int(j))
                    if opr == "-":
                        res.append(int(i)-int(j))
    if len(res) == 0:
        res.append(int(expr))
    return res


print(differentwayParanthesis("2*3-4*5"))
