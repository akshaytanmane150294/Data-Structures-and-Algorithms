class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head
        self.curr = head

    def append_list(self, data):
        newData = Node(data)
        if self.head is None:
            self.head = newData
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newData

    def swappingNodesLL(self, k):
        count = 0
        self.curr = self.head
        node1 = self.head
        node2 = self.head
        while self.curr:
            count += 1
            self.curr = self.curr.next

        countnode1 = 1
        while k > countnode1:
            node1 = node1.next
            countnode1 += 1
        kthnodeEnd = count-k+1
        i = 1
        while i < kthnodeEnd:
            node2 = node2.next
            i += 1
        temp = node1.val
        node1.val = node2.val
        node2.val = temp
        return self.head

    def Passes2approach(self, k):
        temp = self.head
        p1 = None
        p2 = None
        while temp:
            if p2 is not None:
                p2 = p2.next
            k -= 1
            if k == 0:
                p1 = temp
                p2 = self.head
            temp = temp.next

        temp1 = p1.val
        p1.val = p2.val
        p2.val = temp1
        return self.head

    def print(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for i in [1, 2, 3, 4, 5]:
    obj.append_list(i)
# node = obj.swappingNodesLL(k=2)
node = obj.Passes2approach(k=2)
obj.print(node)
