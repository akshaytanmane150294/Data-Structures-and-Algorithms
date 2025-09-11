

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def solve(self, inorder, postorder, instart, inend, poststart, postend):
        if instart > inend or poststart > postend:
            return None

        root = Node(postorder[postend])
        i = instart

        while i <= inend:
            if inorder[i] == root.val:
                break
            i += 1

        leftsize = i - instart
        rightsize = inend - i

        root.left = self.solve(inorder, postorder, instart,
                               i-1, poststart, poststart+leftsize-1)
        root.right = self.solve(
            inorder, postorder, i+1, inend, postend-rightsize, postend-1)
        return root

    def BTbuild(self, inorder, postorder):

        n = len(inorder)
        instart = 0
        inend = n-1

        n = len(postorder)
        poststart = 0
        postend = n-1

        return self.solve(inorder, postorder, instart, inend, poststart, postend)


obj = Node()
print(obj.BTbuild([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]))
