

def cirPermutationaBR(n, start):
    # 1 << 2 means 2^ given num
    val = 1 << n
    for i in range(val):
        list.append(start ^ i ^ (i >> 1))
    return list


cirPermutationaBR(2, 3)
