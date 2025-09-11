import sys

# Increase recursion limit to handle deep recursions
sys.setrecursionlimit(10**6)
# cook your dish here


class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, data=None):
        self.root = data

    def insertionBSTroot(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insertionBST(self.root, data)

    def insertionBST(self, root, data):
        if data < root.val:
            if root.left:
                self.insertionBST(root.left, data)
            else:
                root.left = Node(data)
        else:
            if root.right:
                self.insertionBST(root.right, data)
            else:
                root.right = Node(data)
        return self.root


def LowestCommonAnce(self, root, p, q, r):
    if root is None:
        return None
    if root.val == q or root.val == p or root.val == r:
        return root.val

    leftLCA = self.LowestCommonAnce(self.root.left, p, q, r)
    rightLCA = self.LowestCommonAnce(self.root.right, p, q, r)

    if leftLCA and rightLCA:
        return root.val
    elif leftLCA is not None:
        return leftLCA
    else:
        return rightLCA


def makeTree(edges, n):
    nodes = {}
    for i in range(1, n+1):
        nodes[i] = Node(i)
    root = None

    for parent, child in edges:
        if parent == -1:
            root = nodes[child]
        else:
            if nodes[parent].left is None:
                nodes[parent].left = nodes[child]
            else:
                nodes[parent].right = nodes[child]
    return root


for _ in range(int(input())):
    n = int(input())
    edges = []
    for _ in range(n):
        parent, child = map(int, input().split())
        edges.append((parent, child))
    a, b, c = map(int, input().split())
    root = makeTree(edges, n)
    ans = LowestCommonAnce(root, a, b, c)
    print(ans)
