class Solution:
    def solve(self, x):
        ans = 0
        INT_min = -2**31
        INT_max = 2**31 - 1
        while x:
            val = x % 10
            if ans > INT_max // 10 or (ans == INT_max // 10 and val > 7):
                return 0
            ans =  ans * 10 + val
            x //=  10
        if ans > (INT_max) or ans < INT_min:
            return 0
        return ans

    def reverse(self, x: int) -> int:
        if x == 0:
            return 0
        
        if str(x)[0] == "-":
            sign = -1
            return self.solve(abs(x)) * sign
        else:
            return self.solve(abs(x))
            
        
        

    