

def footbal(string):
    n = len(string)
    count = 0
    count2 = 0
    for i in range(n):
        if string[i] == '0':
            count += 1
            count2 = 0
            if count >= 7:
                return "YES"
        elif string[i] == '1':
            count2 += 1
            count = 0
            if count2 >= 7:
                return "YES"
    return "NO"


situation = str(input())
print(footbal(situation))
