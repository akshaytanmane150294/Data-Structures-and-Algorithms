

import heapq


def kthsmallest(num, k):
    stk = []
    for digit in num:
        while stk and k > 0 and stk[-1] > digit:
            stk.pop()
            k -= 1
        stk.append(digit)

    while k > 0:
        stk.pop()
        k -= 1
    result = ''.join(stk).lstrip('0')
    return result


print(kthsmallest("1432219", 3))
