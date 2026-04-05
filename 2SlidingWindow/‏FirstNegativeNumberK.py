
def firstNegativek(arr, k):
    n = len(arr)
    temp = []
    final = []
    i = 0
    j = 0
    
    while j < n:
        if arr[j] < 0:
            temp.append(arr[j])
        if j-i+1 < k:
            j += 1
        elif j-i+1 == k:
            if not temp:
                final.append(0)
            else:
                final.append(temp[0])
                if arr[i] == temp[0]:
                    temp.pop(0)
            j += 1
            i += 1
    return final
print(firstNegativek([12,-1,-7, 8, -15, 30, 1, 28], 3))