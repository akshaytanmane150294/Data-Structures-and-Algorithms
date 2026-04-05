
def SpiralForm(root):
    s1 = [root]
    s2 = []
    ans = []
    
    while s1 is not None or s2 is not None:
        if s1 is not None:
            while s1 is not None:
                temp = s1.pop(0)
                ans.append(temp.val)
                
                if temp.right:
                    s2.append(temp.right)
                if temp.left:
                    s2.append(temp.left)
        else:
            while s2 is not None:
                temp = s2.pop(0)
                ans.append(temp.val)
                
                if temp.left:
                    s1.append(temp.left)
                if temp.right:
                    s1.append(temp.right)
    return ans