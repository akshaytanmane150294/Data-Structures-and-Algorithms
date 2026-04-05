class Node:
    def __init__(self):
        self.children = {}
        self.eow = False
        
def insertion(words):
    words.sort()
    
    root = Node()
    result = []
    
    for word in words:
        curr = root
        parts = word.split('/')[1:]
        
        ischild = False
        for val in parts:
            #check already Child
            if curr.eow:
                ischild = True
                break
            # make a node
            if val not in curr.children:
                curr.children[val] = Node()
            # update
            curr = curr.children[val]
        
        if not ischild:
            curr.eow = True
            result.append(word)

    return result
            
            
print(insertion(["/a","/a/b","/c/d","/c/d/e","/c/f"]))