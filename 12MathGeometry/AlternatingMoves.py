

def alternatingMoves(arr):
    n = len(arr)
    if n == 1:
        return 'Ramos'
    else:
        for i in range(1, n):
            if arr[i] != arr[i-1]:
                return "Zlatan"
            else:
                return 'Ramos'


print(alternatingMoves([1, 0]))
