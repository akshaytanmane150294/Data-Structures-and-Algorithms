class Node:
    def __init__(self,val=0,next = None):
        self.val = val
        self.next = next
        

def createLL(listNodes):
    if not listNodes:
        return None
    head = Node(listNodes[0])
    current = head
    for val in listNodes[1:]:
        current.next = Node(val)
        current = current.next
    current = head
    return head
    
def binary_decimal(head):
    result = 0
    current = head
    while current:
        result = (result * 2) | current.val
        current = current.next
    return result  

def binary_decimalString(list1):
    # list diya hai to 
    binarystr = ''.join(map(str,list1))
    result = int(binarystr,2)
    return result  

# head = createLL(listNodes=[0,0,1,1,0,1,0])
# print(binary_decimal(head))
# print(binary_decimalString([0,0,1,1,0,1,0]))


def binary_decimal2():
    binarynumber = int('0011010')
    ans = 0
    pow = 1                             # iska mtlb hai 2^0 but 1 islia lia hai multiply krna hai
    while binarynumber > 0:
        rem = binarynumber%10           # remainder nikal 
        ans += rem * pow                 # 2 ke power ke sath multiply 
        
        binarynumber = binarynumber//10 # Update krna mtlb aage bdana
        pow *= 2 #  
    return ans
print(binary_decimal2())