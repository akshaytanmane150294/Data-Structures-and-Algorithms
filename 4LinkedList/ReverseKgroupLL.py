

class Node:
    def __init__(self, node=0, next=None):
        self.node = node
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        newData = Node(data)
        if self.head is None:
            self.head = newData
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newData

    def reverseMgroupLL(self, m):
        if not self.head:
            return self.head
        curr = self.head
        count = 1
        while curr.next:
            count += 1
            curr = curr.next

        dummy = Node(0, self.head)
        prev = dummy

        auxiliryValue = m-1
        for left in range(1, count+1, m):
            right = left + auxiliryValue

            for _ in range(left-1):
                prev = prev.next

            if prev.next:
                curr = prev.next

            for _ in range(right-left):
                temp = curr.next
                curr.next = temp.next
                temp.next = prev.next
                prev.next = temp
        return dummy.next

    def reverse_m_size_groups(head, M):
        if not head or M <= 1:
            return head

        def has_m_nodes(node, m):
            count = 0
            while node and count < m:
                node = node.next
                count += 1
            return count == m

        dummy = Node(0)
        dummy.next = head
        prev = dummy

        while has_m_nodes(prev.next, M):
            curr = prev.next
            for _ in range(M - 1):
                temp = curr.next
                curr.next = temp.next
                temp.next = prev.next
                prev.next = temp

            # move prev to the end of the reversed group
            for _ in range(M):
                prev = prev.next

        return dummy.next


arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
obj = LinkedList()
for i in arr:
    obj.append(i)

obj.reverseMgroupLL(3)
