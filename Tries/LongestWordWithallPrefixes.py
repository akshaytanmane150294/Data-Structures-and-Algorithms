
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

def solve(curr, temp, ans):
    if curr is None:
        return
    for ch in sorted(curr.children): # sort to maintain lexicographical order
        child = curr.children[ch]
        if child.eow:
            temp.append(ch)
            if len(temp) > len(ans[0]):
                ans[0] = ''.join(temp)
            solve(child, temp, ans)
            temp.pop()
            
def LongestWordAllPrefixes(words):
    root = Node()
    for word in words:
        Insertion(root,word)
    curr = root
    temp = []
    ans = [""]
    solve(curr, temp, ans)
    return ans[0]

print(LongestWordAllPrefixes(['a','banana','app','appl','ap','apply','apple']))
