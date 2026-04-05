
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

def startWithProblem(prefix, words):
    root = Node()
    for word in words:
        Insertion(root,word)
        
    curr = root
    for ch in prefix:
        if ch not in curr.children:
            return False
        curr = curr.children[ch]
    return True

print(startWithProblem('moon', ['apple','app','mango','man']))