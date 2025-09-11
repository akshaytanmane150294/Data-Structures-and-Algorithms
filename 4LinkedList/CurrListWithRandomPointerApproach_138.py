class Node:
    def __init__(self, val=0, random=None, next=None):
        self.val = val
        self.next = next
        self.random = random


class LinkedList:
    def __init__(self, head=None) -> None:
        self.head = head

    def append_list(self, data):
        new_node = Node(data[0], data[1])
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next

        last.next = new_node
        return self.head

    def copyListRandomPointerApproch(self):

        if self.head is None:
            return self.head
        curr = self.head
        while curr:
            temp = curr.next
            curr.next = Node(curr.val)
            curr.next.next = temp
            curr = temp
        curr = self.head
        while curr:
            if curr.random is None:
                curr.next.random = None
            else:
                # Original code me
                # curr.next.random = curr.random.next
                curr.next.random = curr.random
            curr = curr.next.next
        curr = self.head
        newHead = self.head.next
        newCurr = newHead
        while curr and newCurr:
            if curr.next is None:
                curr.next = None
            else:
                curr.next = curr.next.next
            if newCurr.next is None:
                newCurr.next = None
            else:
                newCurr.next = newCurr.next.next
            curr = curr.next
            newCurr = newCurr.next
        return newHead


obj = LinkedList()
for i in [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]:
    obj.append_list(i)
print(obj)
copynode = obj.copyListRandomPointerApproch()
print(copynode)
