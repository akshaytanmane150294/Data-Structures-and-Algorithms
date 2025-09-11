

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def DFS(self, root):
        if root is None:
            return [0, 0]
        leftpair = self.DFS(root.left)
        rightpair = self.DFS(root.right)
        withroot = root.val + leftpair[1]+rightpair[1]
        withoutroot = max(leftpair)+max(rightpair)
        return [withroot, withoutroot]

    def houseRobber(self, root):
        return max(self.DFS(root))


obj = BT()
obj.root = Node(3)
obj.root.left = Node(2)
obj.root.right = Node(3)
obj.root.left.right = Node(3)
obj.root.right.right = Node(1)
print(obj.houseRobber(obj.root))
