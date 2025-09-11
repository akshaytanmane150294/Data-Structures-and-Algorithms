

def colourFulStone():
    count = 0
    j = 0
    for i in range(len(instructions)):
        if instructions[i] == string[j]:
            count += 1
            j += 1
    return count + 1


string = list(input())
instructions = list(input())
print(colourFulStone())
