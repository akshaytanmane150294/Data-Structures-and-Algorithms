

class Node:
    def __init__(self, url=str, next=None, prev=None):
        self.url = url
        self.next = next
        self.prev = prev


class BrowserHistory:
    def __init__(self, homepage) -> None:
        self.curr = Node(homepage)

    def visit(self, url):
        new_node = Node(url)
        self.curr.next = new_node
        new_node.prev = self.curr
        self.curr = new_node

    def back(self, steaps):
        while steaps > 0 and self.curr.prev:
            self.curr = self.curr.prev
            steaps -= 1
        return self.curr.url

    def forward(self, steaps):
        while steaps > 0 and self.curr.next:
            self.curr = self.curr.next
            steaps -= 1
        return self.curr.url
