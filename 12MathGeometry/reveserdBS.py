
def ReversedBS(arr,ele):
    start = 0
    end = len(arr)-1
    while start <= end:
        mid = start + (end-start)//2
        if ele == arr[mid]:
            return mid
        elif ele < arr[mid]:
            start = mid+1
        else:
            end = mid-1
print(ReversedBS([30,29,25,17,15,12,8,7,5,4,3],7))