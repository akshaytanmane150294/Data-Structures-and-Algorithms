


def maxConsecutiveOnce(arr, k):
    n = len(arr)
    maxCount = 0
    i = 0
    j = 0
    
    while j < n:
        
        if 