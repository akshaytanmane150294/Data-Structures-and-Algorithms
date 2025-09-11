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

    def reverse(self, head):
        if head is None or head.next is None:
            return head
        last = self.reverse(head.next)
        head.next.next = head
        head.next = None
        return last

    def ReverseLinkedList(self, left, right):
        if not self.head.next or left == right:
            return self.head

        curr = self.head
        count = 1
        newNode = None
        prev = None
        while curr:
            if left <= count <= right:
                newHead = Node(curr.val)
                if prev is None:
                    newNode = newHead
                    prev = newNode
                else:
                    prev.next = newHead
                    prev = newHead
            count += 1
            curr = curr.next
        afterReverse = self.reverse(newNode)
        curr = self.head
        allnodes = curr
        count = 1
        while curr:
            if left <= count <= right:
                curr.val = afterReverse.val
                afterReverse = afterReverse.next
            count += 1
            curr = curr.next
        return allnodes

    def PrintList(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for val in [1, 2, 3, 4, 5]:
    obj.append(val)
node = obj.ReverseLinkedList(2, 4)
obj.PrintList(node)
