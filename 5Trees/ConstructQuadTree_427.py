

class Node:
    def __init__(self, val=None, isleaf=None, topLeft=None, topRight=None, bottomLeft=None, bottomeRight=None):
        self.val = val
        self.isleaf = isleaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomeRight = bottomeRight

    def isAllSame(self, grid, x, y, n):
        val = grid[x][y]
        for i in range(x, x+n):
            for j in range(y, y+n):
                if grid[i][j] != val:
                    return False
        return True

    def solve(self, grid, x, y, n):
        if self.isAllSame(grid, x, y, n):
            return Node(grid[x][y], True)
        else:
            root = Node(1, False)
            root.topLeft = self.solve(grid, x, y, n//2)
            root.topRight = self.solve(grid, x, y+n//2, n//2)
            root.bottomLeft = self.solve(grid, x+n//2, y, n//2)
            root.bottomRight = self.solve(grid, x+n//2, y+n//2, n//2)
            return root

    def constructQuadTree(self, grid):
        return self.solve(grid, 0, 0, len(grid))


obj = Node()
print(obj.constructQuadTree([[0, 1], [1, 0]]))
