
def findMissingAndRepeatedValues(grid):
    n = len(grid)
    hsh = []
    for row in grid:
        hsh.extend(row)
        
    freq = {}
    for i in hsh:
        freq[i] = freq.get(i,0)+1

    repeated = missing = None
    
    for num in range(1,n*n+1):
        if num not in hsh:
            missing = num
            
        elif freq[num] == 2:
            repeated = num
    return [repeated, missing]

print(findMissingAndRepeatedValues( [[1,3],[2,2]]))