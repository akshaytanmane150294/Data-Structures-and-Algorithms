def medianValue(arr1,arr2):
    arr1.extend(arr2)
    n = len(arr1)
    mid = n//2
    
    if n % 2 == 0:
        return (arr1[mid-1]+ arr1[mid])/2
    else:
        return float(arr1[mid])
print(medianValue([1, 2, 3, 4, 5],[6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]))