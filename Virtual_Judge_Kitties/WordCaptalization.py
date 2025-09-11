

def wordCaptalization():
    for i in range(len(string)):
        if string[0].islower():
            string[0] = string[0].capitalize()
    return ''.join(string)


string = list(input())
print(wordCaptalization())
