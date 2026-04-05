# def swap(self, i, j, arr):
#         arr[i], arr[j] = arr[j], arr[i]


def solve(start, arr, k, res):
        if k == 0 or start == len(arr):
            return

        maxIndex = start
        for i in range(start + 1, len(arr)):
            if arr[i] >= arr[maxIndex]:
                maxIndex = i

        for i in range(start + 1, len(arr)):
            if maxIndex != start and arr[maxIndex] > arr[start]:
                
                # Swap
                arr[start], arr[maxIndex] = arr[maxIndex], arr[start]

                # Lists of chars are compared lexicographically
                if arr > res[0]:
                    res[0] = arr.copy()

                solve(start + 1, arr, k - 1, res)

                # backtrack
                arr[start], arr[maxIndex] = arr[maxIndex], arr[start]

        solve(start + 1, arr, k, res)


def maximumSwap(num) -> int:
    s = list(str(num))          # StringBuilder -> list
    res = [s.copy()]            # store best result (by reference)
    k = 2
    solve(0, s, k, res)
    return int("".join(res[0]))

print(maximumSwap('1034'))