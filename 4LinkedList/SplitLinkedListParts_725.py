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

    def SplitLinkedListParts(self, k):
        curr = self.head
        # Handling the case when the head node itself needs to be removed
        count = 0
        while curr:
            count += 1
            curr = curr.next

        remaidner = count % k
        result = count//k
        curr = self.head
        arr = [0]*k
        prev = None
        for i in range(k):
            arr[i] = curr
            for count in range(1, result + (1 if remaidner > 0 else 0) + 1):
                prev = curr
                curr = curr.next
                # Loop body
            if prev is not None:
                prev.next = None
            remaidner -= 1
        return arr

    def splitLinkedListPartssecond(self, k):
        curr = self.head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        curr = self.head
        remainder = count % k
        eachBacketNode = count // k
        arr = []
        newcurr = curr
        while count:
            prev = None
            result = eachBacketNode
            while result:
                if prev is None:
                    prev = newcurr
                else:
                    prev.next = newcurr
                    prev = prev.next
                newcurr = newcurr.next
                result -= 1
            if remainder:
                if prev is None:
                    prev = newcurr
                else:
                    prev.next = newcurr
                    prev = prev.next
                newcurr = newcurr.next
                remainder -= 1
                count -= 1
            prev.next = None
            arr.append(curr)
            curr = newcurr
            count -= eachBacketNode
        return arr

    def print_list(self, arr):
        for node in arr:
            while node:
                print(node.val, end="-->")
                node = node.next
            print("None")


obj = LinkedList()
for val in [1, 2, 3]:
    obj.append(val)
node = obj.SplitLinkedListParts(5)
obj.print_list(node)
