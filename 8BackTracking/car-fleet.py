
def carfleet(target,pos,speed):
    n = len(pos)
    m = len(speed)
    cars = list(zip(pos,speed))
    
    cars.sort(reverse = True) # sort on position 
    
    stk = []
    
    for posi, spe in cars:
        time = (target - posi)//spe
        if not stk or time > stk[-1]:
            stk.append(time)
    return len(stk)

def carfleetgreedy(target,pos,speed):
    cars = list(zip(pos,speed))
    
    cars.sort(reverse = True)
    
    stk = []
    fleetcount = 0
    slowTime = 0
    for posi, spe in cars:
        currTime = (target - posi)//spe
        if currTime > slowTime:
            fleetcount += 1
            slowTime = currTime
        else:
            continue 
    return fleetcount
print(carfleetgreedy(12,[10,8,0,5,3],[2,4,1,1,3]))