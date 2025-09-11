def searchIn2d(nums,target):
        arr = []
        for num in nums:
            arr.extend(num)
        n = len(arr)
        low = 0
        high = n-1
        while low <= high :
            mid = (low+high)//2
            if arr[mid] == target:
                return True
            elif arr[mid] > target:
                high = mid -1
            else:
                low = mid + 1
        return False
print(searchIn2d([[1,3,5,7],[10,11,16,20],[23,30,34,60]],13))