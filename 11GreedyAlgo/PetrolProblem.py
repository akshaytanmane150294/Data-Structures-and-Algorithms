

def petrolProblem(petrol, cost):

    total_surplus = 0
    surplus = 0
    start = 0
    n = len(petrol)

    for i in range(n):
        diff = petrol[i] - cost[i]
        total_surplus += diff
        surplus += diff
        if surplus < 0:
            surplus = 0
            start = i+1
    return start if total_surplus >= 0 else -1


petrol = [5, 8, 2, 8]
cost = [6, 5, 6, 6]
print(petrolProblem(petrol, cost))
