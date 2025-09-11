


def joinFunction1(val):
    res = list(map(int,val))
    res1 = ','.join(map(str,val))
    res2 = ' '.join(map(str,val))
    return res
# print(joinFunction(['a','d','g','h','h','j','j']))
# print(joinFunction1('123456'))

def joinFunction2(val):
    val1 = val[0]
    res = list(map(int,val1))
    return res
# print(joinFunction(['123456']))
# print(joinFunction2('123456'))