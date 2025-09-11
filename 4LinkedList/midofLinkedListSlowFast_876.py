

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        new_date = Node(data)
        if self.head is None:
            self.head = new_date
        last = self.head
        if last.next:
            last = last.next
        last.next = new_date

    def middleOfLL(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow

    def print(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for i in [1, 2, 4, 5]:
    obj.append(i)
obj1 = obj.middleOfLL()
obj.print(obj1)
