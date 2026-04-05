


def reverseWordInString(word):
    if len(word) == 1:
        return word
    
    word.reverse()
    i = 0
    k = 0
    while i < len(word):
        if word[i].isspace():
            word[k:i] = reversed(word[k:i])
            k = i+1
        i += 1
    word[k:i] = reversed(word[k:i])
    return word 
        
print(reverseWordInString(["t","h","e"," ","s","k","y"," ","i","s"," ","b","l","u","e"]))