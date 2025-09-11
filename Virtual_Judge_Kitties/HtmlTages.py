

def htmlTags(string):
    if "</" not in string and ">" not in string:
        return "ERROR"
    else:
        n = len(string)
        firsttag = string[0]
        secondtag = string[1]
        lasttag = string[n-1]
        visited = set()
        for i, value in enumerate(string):
            if (firsttag == value or secondtag == value or lasttag == value) and string[i] not in visited:
                visited.add(string[i])
                continue
            elif string[i].isdigit() or string[i].islower():
                continue
            else:
                return "ERROR"
        return "SUCCESS"


print(htmlTags('Clearly_Invalid'))
