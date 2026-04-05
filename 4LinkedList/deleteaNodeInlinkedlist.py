
class Node:
    def __init__(self, val=None):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert(self, node):
        newnode = Node(node)
        if self.head is None:
            self.head = newnode
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = newnode
        return newnode
    
        
            
    def deleteNode(self, node):
        curr = self.head
        prev = None
        
        # may be node - head bbhi ho skta hai
        while curr is not None and curr.val == node:
            self.head = curr.next
            curr = self.head
        
        while curr is not None:
            if curr.val == node:
                prev.next = curr.next
            else:
                prev = curr
            curr = curr.next
        return self.head 
    
    
    # Since hume previous node ka access nahi hai
    # head defined hi nahi hai
    
    def deleteNode(self, node):
        curr = self.head
        while curr.val == node:
            # direct wo node ke place me nextnode ke value 
            curr.val = curr.val.next
            # skip to next node
            curr.next = curr.next.next
        return self.head    
              

obj = LinkedList()
for i in [2,4,5,6,7]:
    obj.insert(i)

obj.deleteNode(5)
        
        
        
    