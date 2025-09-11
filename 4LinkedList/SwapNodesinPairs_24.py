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

    def swapNodesinPair(self):
        if self.head is None:
            return self.head
        prev = None
        curr = self.head
        count = 1
        newNode = curr
        while curr:
            if count % 2 == 0:
                temp = prev.val
                prev.val = curr.val
                curr.val = temp
            count += 1
            prev = curr
            curr = curr.next
        return newNode

    # using Recursion
    def solve(self, head):
        if head is None or head.next is None:
            return head
        temp = head.next
        head.next = self.solve(head.next.next)
        temp.next = head
        return temp

    def swapNodesinPairRecursion(self):
        curr = self.head
        return self.solve(curr)

    # display
    def printNodes(self, nodes):
        while nodes:
            print(nodes.val, end="-->")
            nodes = nodes.next
        print(None)


obj = LinkedList()
for val in [1, 2, 3, 4]:
    obj.append(val)
node = obj.swapNodesinPair()
node = obj.swapNodesinPairRecursion()
obj.printNodes(node)
