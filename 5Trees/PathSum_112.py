
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def pathSum(self, root, targetsum, sum):
        if root is None:
            return False
        sum = root.val + sum
        if root.left is None and root.left is None:
            if sum == targetsum:
                return True
            return False
        left = self.pathSum(root.left, targetsum, sum)
        right = self.pathSum(root.right, targetsum, sum)
        return left or right

    def pathSumUsing_Que(self, root, targetSum):
        if root is None:
            return False
        from collections import deque
        queue = deque([(root, targetSum)])
        while queue:
            node, k = queue.popleft()
            if not node.left is None and not node.right is None and node.val == k:
                return True
            if node.left:
                queue.append((node.left, k-node.val))
            if node.right:
                queue.append((node.right, k-node.val))
        return False


obj = Bst()

obj.root = Node(5)
obj.root.left = Node(4)
obj.root.left.left = Node(11)
obj.root.left.left.right = Node(2)
obj.root.left.left.left = Node(7)

obj.root.right = Node(8)
obj.root.right.left = Node(18)
obj.root.right.right = Node(4)
obj.root.right.right.right = Node(1)

# Second Example
# obj.root = Node(1)
# obj.root.left = Node(2)
# obj.root.right = Node(3)

output = 0
targetsum = 22
print(obj.pathSum(obj.root, targetsum, output))
