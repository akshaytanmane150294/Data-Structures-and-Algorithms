

#Prefix Max
# a[0] <= a[1] <= a[2].....<= a[n-1]
# a[i] > prev
# prev = a[0]
def makearraydecreasing(arr):
    n = len(arr)
    prev = arr[0]
    count = 0
    for i in range(n):
        if arr[i] >= prev:
            prev = arr[i]
            count += 1
        elif arr[i] < prev:
            arr[i] = prev
    return count
print(makearraydecreasing([4,2,5,3,5]))