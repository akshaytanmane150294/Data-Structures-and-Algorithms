
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def adding(self, data):
        new_data = ListNode(data)
        if self.head is None:
            self.head = new_data
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_data
        return self.head    
    
def deleteDuplicates(head):
    if not head:
        return None

    # Step 1: Count frequency of each value
    freq = {}
    curr = head

    while curr:
        freq[curr.val] = freq.get(curr.val, 0) + 1
        curr = curr.next

    # Step 2: Create new linked list with only unique values
    dummy = ListNode(0)
    curr = dummy
    for value in sorted(freq.keys()):
        if freq[value] == 1:
            curr.next = ListNode(value)
            curr = curr.next
    return dummy.next

def deleteDuplicatesspaceOP(head):
    dummy = ListNode(0)
    dummy.next = head
    
    prev = dummy 
    curr = head
    
    while curr:
        if curr.next and curr.val == curr.next.val:
            while curr.next and curr.val == curr.next.val:
                curr = curr.next
            prev.next = curr.next
        else:
            prev = prev.next
        
        curr = curr.next
    return dummy.next
    
        

obj = LinkedList()
arr = [1,2,3,3,4,4,5]
for i in arr:
    obj.adding(i)
deleteDuplicatesspaceOP(obj.head)