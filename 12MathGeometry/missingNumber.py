


def missingNumber(n,arr):
    sum = n*(n+1)//2
    for i in arr:
        sum -= i
    return sum
# print(missingNumber(5, [2 ,3 ,1 ,5]))



# for i in range(1, 5):
#     for j in range(i):
#         print(j+1, end=' ')
#     print()
        
        
# for i in range(1, 5):
#     for j in range(i):
#         print(i, end=' ')
#     print()
        
# for i in range(5, 0, -1):
#     for j in range(1, i+1):
#         print(j, end=' ')
#     print()
    
    
n = 4
for i in range(1, n+1):
    print(" "*(n-i) + " *"*i)