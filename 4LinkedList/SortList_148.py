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

    def reverseLL(self, node):
        curr = node
        prev = None
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev

    def mergeSortedList(self, left, right):
        newHead = Node(0)
        curr = newHead
        list1 = left
        list2 = right
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        if list1 is not None:
            curr.next = list1
        if list2 is not None:
            curr.next = list2
        return newHead.next

    def SortMid(self, node):
        if node is None or node.next is None:
            return node
        slow = node
        fast = node
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second_half = slow.next
        slow.next = None
        first_half = node
        left_part = self.SortMid(first_half)
        right_part = self.SortMid(second_half)
        return self.mergeSortedList(left_part, right_part)

    def SortList(self):
        newAlllist = self.SortMid(self.head)
        while newAlllist:
            print(newAlllist.val, end="-->")
            newAlllist = newAlllist.next
        print("None")

    # def printNodes(self, nodes):
    #     while nodes:
    #         print(nodes.val, end="-->")
    #         nodes = nodes.next
    #     print(None)


obj = LinkedList()
for val in [-1, 5, 3, 4, 0]:
    obj.append(val)
node = obj.SortList()
# obj.printNodes(node)
