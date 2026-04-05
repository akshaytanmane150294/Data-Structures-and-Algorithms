# Insert all words	O(S)
# LCP traversal	O(L)
# Total	O(S + L)
class Node:
    def __init__(self):
        self.children = {}
        self.eow = False

def insertion(datas):
    root = Node()
    for data in datas:
        curr = root
        for ch in data:
            if ch not in curr.children:
                curr.children[ch] = Node()
            curr = curr.children[ch]
        curr.eow = True
    return root


def longestCommonPrefix(root):
    curr = root 
    prefix = ""
    while curr:
        # stop if 
        # More than one Child
        if len(curr.children) != 1 or curr.eow:
            break
        ch = next(iter(curr.children))
        prefix += ch
        curr = curr.children[ch]
    return prefix

root = insertion(["flower","flow","flight"])
print(longestCommonPrefix(root))

# def longestCommonPrefix(strs):
#     n = len(strs)
#     ans = ""
#     for i in range(len(strs[0])):
#         # first word ka first char
#         char = strs[0][i]
#         flag = True
#         for j in range(1,n):
#             # second word and third word ka ek letter check
#             if i >= len(strs[j]) or char != strs[j][i]:
#                 flag = False
#                 break
        
#         if flag == False:
#             break
#         else:
#             ans += char
#     return ans
# print(longestCommonPrefix(["flower","flow","flight"]))