class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
class BT:
    def __init__(self,root=None):
        self.root = root
        
    def insertLevelOrder(self, key):
        # If tree is empty
        if self.root is None:
            self.root =  Node(key)
            return
        
        queue = [self.root]

        while queue:
            current = queue.pop(0)

            # Check left child
            if current.left is None:
                current.left = Node(key)
                break
            else:
                queue.append(current.left)

            # Check right child
            if current.right is None:
                current.right = Node(key)
                break
            else:
                queue.append(current.right)

        return self.root
    
    
    def solve(self, root, res):
        if root is None:
            return 0
        
        leftside = self.solve(root.left, res)
        rightside = self.solve(root.right, res)
        
        temp = 1 + max(leftside, rightside)
        ans = max(temp, 1 + leftside + rightside)
        res[0] = max(ans, res[0])
        return temp
            
    def DiameterBT(self, root):
        res = [float('-inf')]
        self.solve(root, res)
        return res[0]-1


obj = BT()
for i in [1,2,3,4,5]:
    obj.insertLevelOrder(i)
print(obj.DiameterBT(obj.root))