

def StoneOnTable():
    count = 0
    temp = ''
    for i in range(n):
        if string[i] == temp:
            count += 1
        temp = string[i]
    return count


n = int(input())
string = list(input())
print(StoneOnTable())
