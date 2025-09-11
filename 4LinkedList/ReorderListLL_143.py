

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:

    def __init__(self, head=None):
        self.head = head

    def append_list(self, data):
        newdata = Node(data)
        if self.head is None:
            self.head = newdata
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newdata

    def reorderListLL(self):
        def reverseLL(node):
            curr = node
            prev = None
            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            return prev

        slow = self.head
        fast = self.head
        while fast and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        second_half = reverseLL(slow)
        curr = self.head

        while second_half.next is not None:
            temprev = second_half.next
            temp = curr.next
            curr.next = second_half
            second_half.next = temp
            curr = temp
            second_half = temprev
        return self.head


obj = LinkedList()
for i in [1, 2, 3, 4]:
    obj.append_list(i)

curr = Node(0)
node = obj.reverseRecursion(curr)
