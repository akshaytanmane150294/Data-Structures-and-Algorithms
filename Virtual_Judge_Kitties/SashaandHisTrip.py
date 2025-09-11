def sashaonTrip(n, v):
    if v >= n - 1:
        # Cheapest case: buy everything at city 1 (cost per liter = 1)
        return n - 1

    money = 0
    # Buy as much as possible at city 1
    money += v
    fuel = v

    # Now go from city 2 to n - 1
    for i in range(2, n):
        fuel -= 1  # Travel to next city
        if fuel < n - i:
            money += i  # Buy 1 liter at current city i
            fuel += 1
    return money


n, v = map(int, input().split())
print(sashaonTrip(n, v))
