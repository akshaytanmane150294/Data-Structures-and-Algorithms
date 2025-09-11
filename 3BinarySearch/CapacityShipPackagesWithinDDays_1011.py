def shipWithinDays(weights, days):
    n = len(weights)
    left = max(weights)
    allSum = 0
    for i in weights:
        allSum += i
    right = allSum
    result = -1

    def is_valid(weights, n, days, mid):
        if n < days:
            return -1
        day = 1
        sum = 0
        for i in range(n):
            sum += weights[i]
            if sum > mid:
                day += 1
                sum = weights[i]
            if day > days:
                return False
        return True

    while left <= right:
        mid = left + (right-left)//2
        if is_valid(weights, n, days, mid) == True:
            result = mid
            right = mid-1
        else:
            left = mid+1
    return result


weights = [1, 2, 3, 1, 1]
days = 4
print(shipWithinDays(weights, days))
