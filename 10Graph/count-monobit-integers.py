
def BinaryNum(num):
    ans = ''
    while num > 0:
        bit = num & 1
        ans =  str(bit) + ans
        num = num >> 1
    return '0' if not ans else ans
        
def countMonobit(n: int) -> int:
    arr = []
    for i in range(n+1):
        arr.append(i)

    prefixSum = [0]*(n+1)
    for i in range(len(arr)):
        prefixSum[i] = BinaryNum(arr[i])
    
    count = 0
    for val in prefixSum:
        if '0' in val and '1' in val:
            continue
        else:
            count += 1
    return count
print(countMonobit(2))