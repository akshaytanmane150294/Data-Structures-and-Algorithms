
import math
def findDistance(p1,p2):
    dis_all  = math.sqrt((p1[0]-p2[0])**2+(p1[1]-p2[1])**2)
    return dis_all

def Euclidean_distance(points):
    n = len(points)
    min_dist = float('inf')
    for i in range(n):
        for j in range(n):
            if i != j:
                distance = findDistance(points[i],points[j])
                if min_dist > distance:
                    min_dist = distance
    return min_dist
print(Euclidean_distance([[-1, -2], [0, 0], [1, 2], [2, 3]]))