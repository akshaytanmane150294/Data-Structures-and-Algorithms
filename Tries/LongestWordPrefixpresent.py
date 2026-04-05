class Node:
    def __init__(self):
        self.children = {}
        self.eow = False
    

def Insertion(root,word):
    curr = root
    hsh = {}
    
    for ch in word:
        if ch not in curr.children:
            curr.children[ch] = Node()
            prefix += ch
        hsh[prefix] += 1
        curr = curr.children[ch]
    curr.eow = True
    
    
    

def longestWordPrefix(words):
    root = Node()
    for word in sorted(words):
        Insertion(root, word)
    
    
    
    