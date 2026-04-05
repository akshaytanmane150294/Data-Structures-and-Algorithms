
def onlineStock(n,arr):
    stk = []
    span = [0]*n
    for i in range(n):
        while len(stk) > 0 and arr[stk[-1]] <= arr[i]:
            stk.pop()
        if not stk:
            span[i] = i + 1
        else:
            span[i] = i - stk[-1]
        stk.append(i)
    return span
            
print(onlineStock(7,[100 ,80 ,60 ,70 ,60 ,75 ,85]))


class StockSpanner:
    def __init__(self):
        self.stk = []
        
    def next(self, price: int) -> int:
        span = 1
        while len(self.stk) > 0 and self.stk[-1][0] <= price:
            span += self.stk.pop()[1]
            
        self.stk.append((price, span))
        return span
        


# Your StockSpanner object will be instantiated and called as such:
obj = StockSpanner()
param_1 = obj.next(100)