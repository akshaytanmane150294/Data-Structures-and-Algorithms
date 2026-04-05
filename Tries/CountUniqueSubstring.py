

class Node:
    def __init__(self):
        self.children = {}
        self.eow = False

def Insertion(root,word):
    curr = root
    for ch in word: #single word 
        if ch not in curr.children:
            curr.children[ch] = Node()
        curr = curr.children[ch]
    curr.eow = True
    return root

def countNode(root):
    if root is None:
        return 0
    count = 0
    for child in root.children.values():
        if child is not None:
            count += countNode(child)
    return count + 1

def CountUniqueSubstring(strs):
    n = len(strs)
    root = Node()
    for i in range(n):
        suffix = strs[i:]
        Insertion(root,suffix)
    curr = root
    return countNode(curr)
print(CountUniqueSubstring("ababa"))   