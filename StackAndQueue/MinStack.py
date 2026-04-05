class MinStack:

    def __init__(self):
        self.stk = []
        self.minstk = []

    def push(self, val: int) -> None:
        self.stk.append(val)
        if not self.minstk or val <= self.minstk[-1]:
            self.minstk.append(val)
        else:
            self.minstk.append(self.minstk[-1])

    def pop(self) -> None:
        # val pop
        self.stk.pop()
        self.minstk.pop()
        
    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        # minval pop
        return self.minstk[-1]
        


# Your MinStack object will be instantiated and called as such:
obj = MinStack()
obj.push(-2)
obj.push(0)
obj.push(-3)
obj.getMin()
obj.pop()
obj.top()
obj.getMin()