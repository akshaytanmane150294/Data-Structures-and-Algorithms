class Node:
    def __init__(self):
        self.children = {}
        self.sig = ""
        
def dfscollectsAll(curr,path,res):
    for name, child in curr.children.items():
        path.append(name)
        res.append(list(path))
        dfscollectsAll(child, path, res)
        path.pop()
    return res
        
def dfsdeleteDuplicate(curr, hsh):
    #deleting list
    deletelist = []
    
    for name, child in curr.children.items():
        # duplicate count > 1
        if child.children and hsh.get(child.sig, 0) > 1:
            deletelist.append(name)
        else:
            dfsdeleteDuplicate(child, hsh)

    # delete duplicate children
    for name in deletelist:
        del curr.children[name]
    

# from collections import defaultdict
def dfsSerialize(curr, hsh):
    # signature collect
    parts = []
    for name in sorted(curr.children):
        child = curr.children[name]
        signature = dfsSerialize(child, hsh)
        parts.append(name + signature)
        
    # current signature
    curr.sig = '('+ "".join(parts)+ ')'
    
    # count signature
    hsh[curr.sig] = hsh.get(curr.sig, 0) + 1
    return curr.sig
    


def insertion(paths):
    #Lexicographical sorting se: Trie cleanly build hota hai
    paths.sort()
    root = Node()
    for path in paths:
        curr = root
        for i in range(len(path)):
            #check word in children
            if path[i] not in curr.children:
                curr.children[path[i]] = Node()
            #update curr
            curr = curr.children[path[i]]
    map = {}
    dfsSerialize(root, map)
    dfsdeleteDuplicate(root, map)
    return dfscollectsAll(root,[], [])

print(insertion([["a"],["c"],["a","b"],["c","b"],["a","b","x"],["a","b","x","y"],["w"],["w","y"]]))