import math
# Minimum radius for all routers:
def minimum_radius(x_coords, y_coords):
    n = len(x_coords)
    max_min_dist = 0
    for i in range(n): # har router ke lia
        min_dist = float('inf')
        for j in range(n):
            if i != j :
                distance = math.sqrt((x_coords[j]-x_coords[i])**2 + (y_coords[j]-y_coords[i])**2)
                min_dist = min(min_dist,distance)
        max_min_dist = max(min_dist,max_min_dist)
    return math.ceil(max_min_dist)

   

# Sample input 2 Router
x_coords = [1, 4]
y_coords = [2, 6]

# Sample input 3 Router
# x_coords = [1, 4, 4]
# y_coords = [2, 6, 6]

# Call the function
# result = minimum_radius(x_coords, y_coords)
# print("Minimum radius for all routers:", result)




# # Python program to find closet point
# import math

# # Function to compute Euclidean distance between two points
# def distance(p1, p2):
#     return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

# # Function that returns the smallest distance
# # between any pair of points
# def minDistance(points):
#     n = len(points)
    
#     minDist = float('inf')  

#     # Brute force to check all pairs
#     for i in range(n):
#         for j in range(i + 1, n):
#             dist = distance(points[i], points[j])
#             if dist < minDist:
#                 minDist = dist
    
#     # Return the smallest distance
#     return minDist

# if __name__ == "__main__":
#     points = [[-1, -2], [0, 0], [1, 2], [2, 3]]

#     res = minDistance(points)

#     print(f"{res:.6f}")