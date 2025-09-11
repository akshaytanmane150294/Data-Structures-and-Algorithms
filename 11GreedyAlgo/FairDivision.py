

def fairDivision(one, two):
    if (one == 1 and two == 1) or (one == 0 and two % 2 != 0) or (one % 2 != 0 and two == 0):
        print("NO")
    elif (one == two and one % 2 == 0 and two % 2 == 0) or (one % 2 == 0 and two % 2 == 0):
        print("YES")
    else:
        if abs(one - (two*2)) % 2 == 0:
            print("YES")
        else:
            print("NO")


for _ in range(int(input())):
    n = int(input())
    arr = list(map(int, input().split()))
    one = arr.count(1)
    two = arr.count(2)
    fairDivision(one, two)
