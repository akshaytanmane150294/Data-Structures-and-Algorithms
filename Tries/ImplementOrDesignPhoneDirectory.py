


class Node:
    def __init__(self):
        self.children = {}
        self.eow = False
        self.words = set()
    

def Insertion(root,word):
    curr = root
    for ch in word:
        if ch not in curr.children:
            curr.children[ch] = Node()
        curr = curr.children[ch]
        curr.words.add(word)
    curr.eow = True
    return root

def Search(root,word):
    curr = root
    for ch in word:
        if ch not in curr.children:
            return False
        curr = curr.children[ch]
    return curr.eow

def DesignPhoneDirectory(s,contact):
    
    root = Node()
    for word in sorted(contact): # Use set to remove duplicates
        Insertion(root, word)
        
    curr = root
    ans = []
    for ch in s:
        if ch in curr.children:
            curr = curr.children[ch]
            ans.append(sorted(curr.words)) # set value after sorting add 
        else:
            while len(ans) < len(s):
                ans.append(['0'])
            break
        
    for idx, matches in enumerate(ans):
        print(f"Suggestions for prefix '{s[:idx+1]}': {matches}")
DesignPhoneDirectory("ali",["alice", "bob", "ali", "alicia"])
