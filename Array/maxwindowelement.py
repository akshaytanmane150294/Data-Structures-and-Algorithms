
from collections import deque

def maxSlidingWindow(nums,k):
        n = len(nums)
        que = deque()
        res = []
        # window me loop or har element jo check kiya que ke back element se
        for i in range(k):
            while len(que) > 0 and nums[que[-1]] <= nums[i]:
                que.pop()
            que.append(i)
        
        # window hone ke bad i = k to n and front ko res me dal
        for i in range(k, n):
            res.append(nums[que[0]])
            # window se bahar element nikal rhe hai
            while len(que) > 0 and que[0] <= i - k:
                que.popleft()
                
            while len(que) > 0 and nums[que[-1]] <= nums[i]:
                que.pop()
                
            que.append(i)
            
        res.append(nums[que[0]])
        return res
            
print(maxSlidingWindow([1,3,-1,-3,5,3,6,7],3))