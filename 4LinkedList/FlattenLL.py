class Node:
    def __init__(self, node=0, next=None):
        self.node = node
        self.next = next
        self.child = None


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        newData = Node(data)
        if self.head is None:
            self.head = newData
            return

    def flattenObj(self):
        curr = self.head
        stack = []
        while curr:
            if curr.child:
                if curr.next:
                    stack.append(curr.next)
                curr.next = curr.child
                curr.child = None
            if not curr.next and stack:
                curr.next = stack.pop()
            curr = curr.next
        return self.head


obj = LinkedList()
obj.append(1)
obj.head.next = Node(2)
obj.head.next.next = Node(3)
obj.head.next.next.next = Node(6)
obj.head.next.next.next.child = Node(5)
obj.head.next.next.next.next = Node(9)
obj.head.next.child = Node(4)
obj.head.next.child.next = Node(8)
obj.head.next.child.child = Node(7)
obj.flattenObj()
