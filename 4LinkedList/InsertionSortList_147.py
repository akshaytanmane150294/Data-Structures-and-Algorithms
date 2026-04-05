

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

    def reverseList(self, head):
        if head is None or head.next is None:
            return head
        last = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return last

    def insertionListRecursion(self):
        # curr = self.head
        # newHead = Node(0)
        # while curr:
        #     newNode = newHead
        #     temp = curr.next
        #     while newNode.next and newNode.next.val < curr.val:
        #         newNode = newNode.next

        #     curr.next = newNode.next
        #     newNode.next = curr
        #     curr = temp
        # return newHead.next
        curr = self.head.next
        last = self.head
        while curr:
            if curr.val >= last.val:
                last = curr
                curr = curr.next
                continue
            last.next = curr.next

            prev = None
            startt1 = self.head
            while startt1 != last.next:
                if startt1.val > curr.val:
                    break
                prev = startt1
                startt1 = startt1.next
            if prev == None:
                curr.next = self.head
                self.head = curr
            else:
                curr.next = last.next
                last.next = curr
            curr = last.next
        return self.head

    def print_list(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for val in [4, 2, 1, 3]:
    obj.append(val)
node = obj.insertionListRecursion()
obj.print_list(node)
