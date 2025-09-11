

def IntegerToRoman(n):

    hsh = {
        1000: 'M',
        900:  'CM',
        500:  'D',
        400:  'CD',
        100:  'C',
        90:   'XC',
        50:   'L',
        40:   'XL',
        10:   'X',
        9:    'IX',
        5:    'V',
        4:    'IV',
        1:    'I'
    }
    string = ''
    times = 0
    while n != 0:
        for k in hsh.keys():
            if k <= n:
                times = n//k
                string += hsh[k]*times
                n %= k
                continue
    return string


print(IntegerToRoman(58))
