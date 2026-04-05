

class Node:
    def __init__(self):
        self.children = [None] * 26
        self.eow = False

def insertData(datas):
    # O(L)
    root = Node()
    for data in datas:
        curr = root
        for i in range(len(data)):
            idx = ord(data[i]) - ord('a')
            if curr.children[idx] is None:
                # add new node
                curr.children[idx] = Node()
            
                # word Khatm to True
            if i == len(data) - 1:
                curr.children[idx].eow = True
                # Update
            curr = curr.children[idx] 
    return root

def search(root,word):
    # root = Node()
    for i in range(len(word)):
        idx = ord(word[i]) - ord('a')
        if root.children[idx] is None:
            return False
        root = root.children[idx]
    return root.eow   

root = insertData(['the','a','there','their','any'])
print(search(root,'there'))