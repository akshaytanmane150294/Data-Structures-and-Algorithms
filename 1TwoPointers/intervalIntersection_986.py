def intervalIntersection(list1, list2):
    n = len(list1)
    m = len(list2)
    i = 0
    j = 0
    result = []
    while i < n and j < m:
        sp1, ep1 = list1[i][0], list1[i][1]
        sp2, ep2 = list2[j][0], list2[j][1]
        # Intersection
        if ep1 >= sp2 and ep2 >= sp1:
            first, second = max(sp1, sp2), min(ep1, ep2)
            result.append([first, second])

        # No intersection - B start hua jab A already end ho gya tha
            # - A start hua jab B already end ho gya tha
        # if sp2 > ep1 :
        #     i+=1
        # elif sp1 > ep2:
        #     j+=1
        # else:
        #     if ep1 < ep2:
        #         i+=1
        #     else:
        #         j+=1

        if ep2 > ep1:
            i += 1
        else:
            j += 1
    return result


firstList = [[0, 2], [5, 10], [13, 23], [24, 25]]
secondList = [[1, 5], [8, 12], [15, 24], [25, 26]]
# firstList = [[1, 3], [5, 9]]
# secondList = []
print(intervalIntersection(firstList, secondList))
