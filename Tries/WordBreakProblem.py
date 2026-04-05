# Time: O(n² * m)
# (Each split + Trie search of each word)

# Space: O(n + total Trie size)
class Node:
    def __init__(self):
        self.children = {}
        self.eow = False

def insertion(root, data):
    curr = root
    for ch in data:
        if ch not in curr.children:
            curr.children[ch] = Node()
        curr = curr.children[ch]
    curr.eow = True
    return root

def search(root,word):
    curr = root
    for ch in word:
        if ch not in curr.children:
            return False
        curr = curr.children[ch]
    return curr.eow

def solve(root,s):
    if len(s) == 0:
        return True
    for i in range(1,len(s)+1):
        firstpart = s[:i]
        secondpart = s[i:]
        if search(root, firstpart) and solve(root, secondpart):
            return True
    return False

def wordBreakProblem(s, datas):
    root = Node()
    for word in datas:
        insertion(root, word)
    return solve(root, s)
            
print(wordBreakProblem("leetcode", ["leet","code"]))
    
# memoization

def solve(root,s,memo):
    if s in memo:
        return memo[s]
    if len(s) == 0:
        return True
    for i in range(1,len(s)+1):
        firstpart = s[:i]
        secondpart = s[i:]
        if search(root, firstpart) and solve(root, secondpart,memo):
            memo[s] = True
            return True
    memo[s] = False
    return False

def wordBreakProblem(s, datas):
    root = Node()
    for word in datas:
        insertion(root, word)
    return solve(root, s, {})