class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        new_data = Node(data)
        if self.head is None:
            self.head = new_data
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_data

    def ReverseLinkedList(self):
        curr = self.head
        prev = None
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        self.head = prev

    def ReverseLLRecursive(self, node):

        if node is None or node.next is None:
            return node

        new_head = self.ReverseLLRecursive(node.next)
        node.next.next = node
        node.next = None
        return new_head

    def reverse(self):
        new_reverse = self.ReverseLLRecursive(self.head)
        while new_rever:
            print(new_rever.val, end="-->")
            new_rever = new_rever.next
        print("None")


obj = LinkedList()
for val in [1, 2, 4]:
    obj.append(val)
obj.reverse()
