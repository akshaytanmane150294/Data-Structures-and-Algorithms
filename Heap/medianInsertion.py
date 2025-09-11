

def addingNumber(num):
    maxHeapleft = []
    minHeapright = []
    if len(maxHeapleft) == len(minHeapright):
        minHeapright.append(num)
        maxHeapleft.append(minHeapright.pop(max(minHeapright)))
    else:
        maxHeapleft.append(num)
        minHeapright.append(maxHeapleft.pop(min(maxHeapleft)))
print(addingNumber)

def medianFinder(num):
    maxHeapleft = []
    minHeapright = []
    if len(maxHeapleft) == len(minHeapright):
        doubleAus = (minHeapright+maxHeapleft)/2.0
        return doubleAus
    else:
        return minHeapright * 1.0
medianFinder(4)