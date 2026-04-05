from collections import deque


class Node:
    def __init__(self, key):
        self.val = key
        self.right = None
        self.left = None


def InsertingNode(arr):
    root = Node(arr[0])  # Array ka phla node aya node me liya bas
    queue = deque([root])  # deque bnaya root ko
    idx = 1

    while len(queue) > 0 and idx < len(arr):
        temp = queue.popleft()

        if idx < len(arr):
            first = arr[idx]
        if idx+1 < len(arr):
            second = arr[idx+1]

        if first != -1:
            temp.left = Node(first)
            queue.append(temp.left)

        if second != -1:
            temp.right = Node(second)
            queue.append(temp.right)

        idx += 2
    return root


def solve(root, count):
    if root is None:
        return True

    # postOrder Traversal Both Subtree
    left = solve(root.left, count)  # left subtree
    right = solve(root.right, count)  # right subtree

    if not left or not right:
        return False

    if root.left and root.left.val != root.val:
        return False

    if root.right and root.right.val != root.val:
        return False
    count[0] += 1
    return True


def univalueSubtree(arr):
    root = InsertingNode(arr)
    count = [0]
    solve(root, count)
    return count[0]


print(univalueSubtree([5, 1, 5, 5, 5, -1, 5]))
