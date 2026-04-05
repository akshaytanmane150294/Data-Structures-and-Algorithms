
# Print 1 to N
def print1ton(n):
    if n == 1:
        print(n)
        return 1
    print1ton(n-1)
    print(n)
print1ton(7)


# Print  N To 1
def print1ton(n):
    if n == 1:
        print(n)
        return 1
    
    print(n)
    print1ton(n-1)
print1ton(7)