class Node:
    def __init__(self, val=0, next=None) -> None:
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None) -> None:
        self.head = head

    def append(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newNode

    def reverse(self, head):
        if head is None or head.next is None:
            return head
        last = self.reverse(head.next)
        head.next.next = head
        head.next = None
        return last

    def addTwoNumbers(self, obj2):
        # lst1 = self.reverse(self.head)
        # lst2 = self.reverse(obj2.head)
        lst1 = self.head
        lst2 = obj2.head
        sum = 0
        carry = 0
        prev = None
        newNode = None
        while lst1 is not None or lst2 is not None:
            if lst1:
                sum += lst1.val
                lst1 = lst1.next

            if lst2:
                sum += lst2.val
                lst2 = lst2.next

            digit = sum % 10   # To left digit 10 --> 0
            carry = sum//10      # To carry like 10 --> 1
            sum = carry
            newHead = Node(digit)
            if prev is None:
                newNode = newHead
                prev = newNode
            else:
                prev.next = newHead
                prev = newHead
        ans = newNode
        if carry:
            newCarry = Node(carry)
            while newNode.next:
                newNode = newNode.next
            newNode.next = newCarry
        return ans

# 2nd approach

    def AddingTwoNumbers(self, l1, l2):
        l1 = l1.head
        l2 = l2.head
        dummy = Node(0)
        current = dummy
        carry = 0
        while l1 or l2 or carry:
            x = l1.val if l1 is not None else 0
            y = l2.val if l2 is not None else 0
            total = x+y+carry
            carry = total // 10
            current.next = Node(total % 10)
            current = current.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next

    def printList(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
obj1 = LinkedList()
obj2 = LinkedList()
for i in [5, 4, 6]:
    obj1.append(i)
for j in [5, 0, 4, 5]:
    obj2.append(j)
node = obj.AddingTwoNumbers(obj1, obj2)
# node = obj1.addTwoNumbers(obj2)
# obj1.printList(node)
