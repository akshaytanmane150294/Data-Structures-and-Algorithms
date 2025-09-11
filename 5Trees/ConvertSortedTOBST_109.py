class BstNode:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class LLNode:
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next


class BST:
    def __init__(self, root=None):
        self.root = root


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def appendList(self, data):
        newNode = LLNode(data)
        if self.head is None:
            self.head = newNode
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newNode

    def midOfLL(self, head):
        if head is None:  # Corner case recursive ke lia
            return None

        if head.next is None:  # Corner case recursive ke lia
            return BstNode(head.val)

        curr = head
        slow = curr
        fast = curr
        slow_prev = None
        while fast and fast.next:  # mid nikala
            slow_prev = slow
            slow = slow.next
            fast = fast.next.next

        root = BstNode(slow.val)  # This is your RootNode
        slow_prev.next = None
        root.left = self.midOfLL(curr)  # Head se mid-prev tak
        root.right = self.midOfLL(slow.next)  # Mid-next se last tak
        return root


obj = LinkedList()
obj1 = BST()
for i in [-10, -3, 0, 5, 9]:
    obj.appendList(i)
obj.midOfLL(obj.head)
