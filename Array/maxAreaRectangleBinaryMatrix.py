class Solution:
    def maxAreaNSLandNSR(self, arr):
        n = len(arr)
        left = []
        right = []
        stk = []
        # Next Smaller left
        
        for i in range(n):
            if len(stk) == 0:
                left.append(-1)
            elif len(stk) > 0 and stk[-1][0] < arr[i]:
                left.append(stk[-1][1])
            elif len(stk) > 0 and stk[-1][0] >= arr[i]:
                while len(stk) > 0 and stk[-1][0] >= arr[i]:
                    stk.pop()
                if len(stk) == 0:
                    left.append(-1)
                else:
                    left.append(stk[-1][1])
            stk.append((arr[i], i))
        
        while len(stk) > 0:
            stk.pop()
            
        # Next Smaller right
        for i in range(n-1, -1, -1):
            if len(stk) == 0:
                right.append(n)
            elif len(stk) > 0 and stk[-1][0] < arr[i]:
                right.append(stk[-1][1])
            elif len(stk) > 0 and stk[-1][0] >= arr[i]:
                while len(stk) > 0 and stk[-1][0] >= arr[i]:
                    stk.pop()
                if len(stk) == 0:
                    right.append(n)
                else:
                    right.append(stk[-1][1])
            stk.append((arr[i], i)) 
        
        right.reverse()
        
        # width = [0]*n
        # for i in range(n):
        #     width[i] = right[i] - left[i] - 1
        
        maxArea = 0
        for i in range(n):
            width = right[i] - left[i] - 1
            Area = width * int(arr[i])
            maxArea = max(Area, maxArea)
        return maxArea

    def maximalRectangle(self, matrix) -> int:
        if len(matrix) == 0:
            return 0
        
        if len(matrix) == 1 and len(matrix[0]) == 1:
            return int(matrix[0][0])

        row = []
        n = len(matrix)
        m = len(matrix[0])

        for j in range(m):
            row.append(matrix[0][j])
            
        h1 = self.maxAreaNSLandNSR(row)
        maxArea = h1

        for i in range(1, n):
            for j in range(m):
                if int(matrix[i][j]) == 0:
                    row[j] = 0
                else:
                    row[j] = int(row[j]) + int(matrix[i][j])
                    
            maxArea = max(maxArea, self.maxAreaNSLandNSR(row))
        return maxArea