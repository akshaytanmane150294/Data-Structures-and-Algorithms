# class Node:
#     def __init__(self, val=None, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def solve(self, n):
        if n % 2 == 0:
            return []
        if n == 1:
            root = Node(0)
            return [root]
        result = []
        for i in range(1, n, 2):
            leftsubtree = self.solve(i)
            rightsubtree = self.solve(n-i-1)
            for nodel in leftsubtree:
                for noder in rightsubtree:
                    root = Node(0)
                    root.left = nodel
                    root.right = noder
                    result.append(root)
        return result

    def AllpossBTwithoutMemoization(self, n):
        return self.solve(n)


# obj = BT()
# print(obj.AllpossBTwithoutMemoization(7))


# Using Memoization

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root
        self.dict = {}

    def solve(self, n):
        if n % 2 == 0:
            return []
        if n == 1:
            root = Node(0)
            return [root]
        if n in self.dict:
            return self.dict[n]
        result = []
        for i in range(1, n, 2):
            leftsubtree = self.solve(i)
            rightsubtree = self.solve(n-i-1)
            for nodel in leftsubtree:
                for noder in rightsubtree:
                    root = Node(0)
                    root.left = nodel
                    root.right = noder
                    result.append(root)
        self.dict[n] = result
        return result

    def AllpossBT(self, n):
        return self.solve(n)


obj = BT()
print(obj.AllpossBT(7))
