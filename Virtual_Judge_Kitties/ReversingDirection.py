

def reversingDirections(n, direction):
    result = []
    finalres = []
    for i in range(n):
        val = direction[i].split('on', 1)  # safer, split at first 'on' only
        if len(val) != 2:
            print("Invalid input format:", direction[i])
            break
        result.append(val)
    i = 0
    j = n-1
    while i < j:
        result[i][1], result[j][1] = result[j][1], result[i][1]
        i += 1
        j -= 1
    for val in result:
        finalres.append(str(val[0]+'on'+str(val[1])))
    print(''.join(map(str, finalres)))


directions = ['Begin on Old Madras Road',
              'Left on Domlur Flyover',
              'Left on 100 Feet Road',
              'Right on Sarjapur Road',
              'Right on Hosur Road',
              'Right on Ganapathi Temple Road']

# 2 nd approach


def reverseDirctions(directions):
    n = len(directions)
    direc = []
    for dir in directions:
        direc.append(dir.split())

    lst = []
    for i in range(1, n):
        if direc[i][0] == 'Right':
            lst.append('Left')
        else:
            lst.append('Right')
    lst.append('Begin')

    lst.reverse()
    direc.reverse()

    for i in range(n):
        rev_direc = [lst[i]]+direc[i][1:]
        print(' '.join(rev_direc))
    print()


directions = ['Begin on Old Madras Road',
              'Left on Domlur Flyover',
              'Left on 100 Feet Road',
              'Right on Sarjapur Road',
              'Right on Hosur Road',
              'Right on Ganapathi Temple Road']
reverseDirctions(directions)
