


def KthSmallestEleInArray(arr,k):
    n = len(arr)
    start = arr[0][0]
    end = arr[-1][-1]
    
    def solve(mid):
        count = 0 
        row = n-1
        col = 0
        while row >= 0 and col < n:
            if arr[row][col] <= mid:
                count += row+1
                col += 1
            else:
                row -= 1
        return count
    
    while start < end:
        mid = (start + end)//2
        
        if solve(mid) < k:
            start = mid+1
        else:
            end = mid
    return start
print(KthSmallestEleInArray([[1,5,9],[10,11,13],[12,13,15]],8))