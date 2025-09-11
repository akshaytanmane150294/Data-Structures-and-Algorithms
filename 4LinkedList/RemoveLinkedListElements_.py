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

    def removeLLElement(self, val):
        curr = self.head
        prev = None
        # Handling the case when the head node itself needs to be removed
        while curr is not None and curr.val == val:
            self.head = curr.next  # Move the head pointer
            curr = self.head

        while curr is not None:
            if curr.val == val:
                prev.next = curr.next
            else:
                prev = curr
            curr = curr.next
        return self.head

    def print_list(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for val in [1, 2, 6, 3, 4, 5, 6]:
    obj.append(val)
node = obj.removeLLElement(6)
obj.print_list(node)
