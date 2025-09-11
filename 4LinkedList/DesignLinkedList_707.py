class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class MyLinkedList:
    def __init__(self, head=None):
        self.head = head

    def get(self, index: int) -> int:
        if index < 0:
            return -1

        curr = self.head
        count = 0
        while curr:
            if count == index:
                return curr.val
            curr = curr.next
            count += 1
        return -1

    def addAtHead(self, val: int) -> None:
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def addAtTail(self, val: int) -> None:
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def addAtIndex(self, index: int, val: int) -> None:
        new_node = Node(val)
        curr = self.head
        count = 1
        while curr.next:        # length of LL
            count += 1
            curr = curr.next

        if count == index:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node
        elif count < index:
            return -1
        elif count > index:
            curr = self.head
            prev = None
            newcount = 0
            while newcount != index:    # Adding new node at prev node
                prev = curr
                curr = curr.next
                newcount += 1
            temp = prev.next
            prev.next = new_node
            new_node.next = temp

    def deleteAtIndex(self, index: int) -> None:
        if index < 0:
            return
        if self.head is None:  # Handle empty list case
            return
        curr = self.head
        if index == 0:  # Special case for deleting the head node
            self.head = curr.next
            return

        count = 0
        prev = None
        while curr:
            if count == index:
                prev.next = curr.next  # Remove the node
                return
            prev = curr
            curr = curr.next
            count += 1


# Your MyLinkedList object will be instantiated and called as such:
obj = MyLinkedList()
obj.addAtHead(1)
# obj.addAtTail(3)
# obj.addAtIndex(1, 2)
# print(obj.get(1))
obj.deleteAtIndex(0)
# print(obj.get(1))
