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

    def partionList(self, x):
        curr = self.head

        newHead = Node(0)
        newCurr = newHead

        newHeadSec = Node(0)
        newCurrsec = newHeadSec
        count = 0
        while curr:
            count += 1
            if curr.val < x:
                newCurr.next = curr
                newCurr = newCurr.next
            else:
                newCurrsec.next = curr
                newCurrsec = newCurrsec.next
            curr = curr.next
        newCurr.next = None
        newCurrsec.next = None

        lastHead = newHead
        while newHead.next:
            newHead = newHead.next
        newHead.next = newHeadSec.next
        outputHead = lastHead
        newcount = 0
        while count > newcount:
            lastHead = lastHead.next
            newcount += 1
        lastHead.next = None
        return outputHead.next

    def partionListSecond(self, x):
        curr = self.head
        small = Node(0)
        large = Node(0)
        smallp = small
        largep = large

        while curr:
            if curr.val < x:
                smallp.next = curr
                smallp = smallp.next
            else:
                largep.next = curr
                largep = largep.next
            curr = curr.next
        smallp.next = large.next
        largep.next = None
        return small.next

    def print_list(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for val in [1, 4, 3, 0, 5, 2]:
    obj.append(val)
# node = obj.partionList(2)
node = obj.partionListSecond(2)
obj.print_list(node)
