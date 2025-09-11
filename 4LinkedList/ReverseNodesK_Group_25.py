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

    def ReverseLLRecursive(self, node):
        if node is None or node.next is None:
            return node
        last = self.ReverseLLRecursive(node.next)
        node.next.next = node
        node.next = None
        return last

    def ReverseLLKgroupsSec(self, k):
        curr = self.head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        group = count//k

        curr = self.head
        prevHead = None
        ansNode = None
        for i in range(group):
            newCurr = curr
            prev = None
            temp = None
            # Reverse K-group
            for i in range(k):
                temp = newCurr.next
                newCurr.next = prev
                prev = newCurr
                newCurr = temp

            if prevHead is None:
                ansNode = prev
            else:
                prevHead.next = prev
            prevHead = curr
            curr = newCurr
        # Link the last incomplete group and
        # if the last group was complete curr would be Null
        prevHead.next = curr
        return ansNode

    def ReverseLinkedListKgroup(self, k):
        curr = self.head
        prev = None
        count = 0
        while curr:
            count += 1
            curr = curr.next
        result = count - count % k
        curr = self.head
        prev = curr
        newNode = Node(0)
        outPutNode = newNode
        while result:
            for i in range(k):
                newCurr = prev
                prev = prev.next
            if newCurr is not None:
                newCurr.next = None
            newNode.next = self.ReverseLLRecursive(curr)
            while newNode.next:
                newNode = newNode.next
            curr = prev
            result -= k
        newNode.next = prev
        return outPutNode.next

    def print(self, outNode):
        while outNode:
            print(outNode.val, end="-->")
            outNode = outNode.next
        print("None")


obj = LinkedList()
for val in [1, 2, 3, 4, 5]:
    obj.append(val)
outNode = obj.ReverseLLKgroupsSec(3)
outNode = obj.ReverseLinkedListKgroup(3)
obj.print(outNode)
