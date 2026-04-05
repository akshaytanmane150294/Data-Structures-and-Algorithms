
def solve(s, h, d, n):
    if n == 1:
        print(f'Moving {n} plate from {s}--->{d}')
        return
    
    solve(s, d, h, n-1)
    
    print(f'Moving {n} plate from {s} --->{d}')
    
    solve(h, s, d, n-1)

def towerOfHanoi(n, sourse,helper,dest):
    return solve(sourse, helper, dest, n)
towerOfHanoi(3, "A","B","C")

