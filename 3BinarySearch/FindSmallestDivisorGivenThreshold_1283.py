def minEatingSpeed(piles, h):
    n = len(piles)
    left = 1
    right = max(piles)

    def canEatAll(piles, mid, h):
        actualHoud = 0
        for i in piles:
            actualHoud += i//mid
            if i % mid != 0:
                actualHoud += 1
        return actualHoud <= h

    while left < right:
        mid = left + (right-left)//2
        if canEatAll(piles, mid, h) == True:
            right = mid
        else:
            left = mid+1
    return left


piles = [3, 6, 7, 11]
h = 8
print(minEatingSpeed(piles, h))
