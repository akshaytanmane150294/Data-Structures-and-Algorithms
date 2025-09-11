class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def appendList(self, data):
        new_data = Node(data)
        if self.head is None:
            self.head = new_data
            return
        last = self.head

        while last.next:
            last = last.next
        last.next = new_data

    def addedAlllist(self, obj2, obj3):
        arr = []
        arr.append(self.head)
        arr.append(obj2.head)
        arr.append(obj3.head)
        return arr
    # def addedAlllist(self, obj2):
    #     arr = []
    #     arr.append([])
    #     arr.append(obj2.head)
    #     return arr

    def MergeTwoSortedlist(self, list1, list2, curr, newNode):
        if not list1:
            return list2

        if not list2:
            return list1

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
        return newNode.next

    def partitionAndMerge(self, start, end, arr):
        if start > end:
            return None
        if start == end:
            return arr[start]

        mid = start + (end-start)//2

        l1 = self.partitionAndMerge(start, mid, arr)
        l2 = self.partitionAndMerge(mid+1, end, arr)
        newNode = Node(0)
        curr = newNode
        return self.MergeTwoSortedlist(l1, l2, curr, newNode)

    def mergeKsortedList(self, arr):
        if arr is None:
            return arr
        n = len(arr)
        left = 0
        right = n-1
        return self.partitionAndMerge(left, right, arr)

    def print(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj1 = LinkedList()
obj2 = LinkedList()
obj3 = LinkedList()
for i in [1, 4, 5]:
    obj1.appendList(i)
for j in [1, 3, 4]:
    obj2.appendList(j)
for k in [2, 6]:
    obj3.appendList(k)
arr = obj1.addedAlllist(obj2, obj3)
node = obj1.mergeKsortedList(arr)
obj1.print(node)


# obj1 = LinkedList()
# obj2 = LinkedList()
# for k in [1]:
#     obj2.appendList(k)

# arr = obj1.addedAlllist(obj2)
# node = obj1.mergeKsortedList(arr)
# obj1.print(node)
