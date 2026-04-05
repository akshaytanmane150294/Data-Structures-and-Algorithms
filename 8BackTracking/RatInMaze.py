
def isSolve(x, y, n):
    return x == n-1 and y == n-1

def isValid(x, y, arr, n):
    return x >= 0 and y >= 0 and x < n and y < n and arr[x][y] == 1

def solve(x, y, arr, n, path, res, choices):
    if isSolve(x, y, n):
        res.append(''.join(path))
        return
    
    for dir, dx, dy in choices:
        newdx = dx+x
        newdy = dy+y
        if isValid(newdx, newdy, arr, n):
            
            # Mark visited
            arr[x][y] = 0
            path.append(dir)
            solve(newdx, newdy, arr, n, path, res, choices)
            
            # BackTracking
            arr[x][y] = 1
            path.pop()


def ratInMaze(arr, n):
    res = []
    path = []
    choices = [('U', -1, 0),('D', 1, 0),('L', 0, -1),('R', 0, 1)]
    
    if arr[0][0] == 1:
        solve(0, 0, arr, n, path, res, choices)
    return res
print(ratInMaze([
        [1, 0, 0, 0],
        [1, 1, 0, 1],
        [1, 1, 0, 0],
        [0, 1, 1, 1]
    ], 4))