# 0 <= val <= 100

class MinStack:

    def __init__(self):
        self.stk = []
        
    def push(self, val: int) -> None:
        
        if not self.stk:
            minvalue = val
        else:
            minvalue = min(val, self.stk[-1] % 101)
            
        newval = val * 101 + minvalue
        self.stk.append(newval)
        
       

    def pop(self) -> None:
        # val pop
        val = self.stk.pop()
        return val
        
        
    def top(self) -> int:
        return self.stk[-1]//101

    def getMin(self) -> int:
        # minval pop
        return (self.stk[-1])%101
        


# Your MinStack object will be instantiated and called as such:
obj = MinStack()
obj.push(2)
obj.push(1)
obj.push(3)
obj.getMin()
obj.pop()
obj.top()
obj.getMin()