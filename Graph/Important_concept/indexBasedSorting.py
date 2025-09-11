def carPooling(trips, capacity):
    # yha pe index 1 pe sorting hua
    # t jo hai wo trips ka ek list hai
    result = sorted(trips, key=lambda t: t[1])
    print(result)


# trips = [[2, 1, 5], [3, 3, 7]]
trips = [[3, 5], [1, 2], [4, 3]]
capacity = 4
print(carPooling(trips, capacity))
