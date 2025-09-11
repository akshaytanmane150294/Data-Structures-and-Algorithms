

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        newdata = Node(data)
        if self.head is None:
            self.head = newdata
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newdata

    def swapingPair(self):
        prev = self.head
        m = 2

        def has_M_node(node, m):
            count = 0
            while node and count < m:
                node = node.next
                count += 1
            return count == m

        while has_M_node(prev, m):
            curr = prev.next
            temp = curr.val
            curr.val = prev.val
            prev.val = temp

            for i in range(m):
                prev = curr.next
        return self.head

    # 2nd Approach
    def pairSwap(self):
        dummy = Node(0)
        dummy.next = self.head
        prev = dummy
        curr = self.head

        while curr and curr.next:
            first = curr
            second = curr.next

            prev.next = second
            first.next = second.next
            second.next = first

            prev = first
            curr = first.next
        return dummy.next


obj = LList()
for val in [5, 19, 19]:
    obj.append(val)
node = obj.pairSwap()
