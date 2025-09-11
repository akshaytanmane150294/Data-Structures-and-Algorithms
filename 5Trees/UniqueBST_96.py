
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.dict = {}

    def solve(self, start, end):
        if start >= end:
            return 1
        if (start, end) in self.dict:
            return self.dict[(start, end)]

        result = 0
        for i in range(start, end+1):
            result += self.solve(start, i-1) * \
                self.solve(i+1, end)
            self.dict[(start, end)] = result
        return result

    def UniqueBST(self, n):
        return self.solve(1, n)


obj = BST()
print(obj.UniqueBST(3))
