
import heapq


def LongesthappyString(a, b, c):
    # n = len(givenStr)
    # map = {}
    newheap = []
    # for i in range(n):
    #     map[givenStr[i]] = map.get(givenStr[i], 0)+1

    # # Maxheap
    # for key, value in map.items():
    #     newheap.append((-value, key))
    if a > 0:
        newheap.append((-a, 'a'))
    if b > 0:
        newheap.append((-b, 'b'))
    if c > 0:
        newheap.append((-c, 'c'))

    heapq.heapify(newheap)
    print(newheap)

    resultStr = ''
    l = len(resultStr)
    while newheap:
        heapval = heapq.heappop(newheap)
        charVal = heapval[0]
        char = heapval[1]

        if len(resultStr) >= 2 and resultStr[l-1] == char and resultStr[l-2] == char:
            if not newheap:
                break

            nextheapVal = heapq.heappop(newheap)

            nextCharval = nextheapVal[0] + 1
            nextchar = nextheapVal[1]
            resultStr += nextchar
            if abs(nextCharval) > 0:
                heapq.heappush(newheap, (nextCharval, nextchar))
        else:
            charVal = heapval[0]+1
            resultStr += char

        if abs(charVal) > 0:
            heapq.heappush(newheap, (charVal, char))
    return resultStr


print(LongesthappyString(1, 1, 7))
