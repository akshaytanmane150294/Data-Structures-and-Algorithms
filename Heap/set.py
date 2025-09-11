# Set in python is unordered and mutable but elements in set are unique and immutable.
aks = set()
aks1 = {}

# set operation
    # Union 
A = {1,2,3,4,5}
B = {4,5,6,7,8}
# print(A|B)   # All unique elements from both Union

    #Intersection
print(A&B)   # All common elements from both Intersection

    # Difference
print(A-B)    # A not in B
print(B-A)    # B not in A

    # Symmetric Difference
print(A^B)    # Elements not common in A and B