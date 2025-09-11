class BrowserHistory:

    def __init__(self, homepage: str):
        self.curr = homepage
        self.stack1 = []
        self.stack2 = []

    def visit(self, url: str) -> None:
        self.stack1.append(self.curr)
        self.curr = url
        self.stack2.clear()

    def back(self, steps: int) -> str:
        while (steps > 0 and len(self.stack1) > 0):
            self.stack2.append(self.curr)
            self.curr = self.stack1[-1]
            self.stack1.pop()
            steps -= 1
        return self.curr

    def forward(self, steps: int) -> str:
        while (steps > 0 and len(self.stack2) > 0):
            self.stack1.append(self.curr)
            self.curr = self.stack2[-1]
            self.stack2.pop()
            steps -= 1
        return self.curr


# Your BrowserHistory object will be instantiated and called as such:
obj = BrowserHistory("leetcode.com")
obj.visit("google.com")
obj.visit("facebook.com")
obj.visit("youtube.com")
obj.back(1)
obj.back(1)
obj.forward(1)
obj.visit("linkedin.com")
obj.forward(2)
obj.back(2)
obj.back(7)
