def reversewordsInstring(string):
    
    newstring = ''.join(map(str,string)).split()
    n = len(newstring)
    start = 0
    end = n-1
    while start <= end:
        newstring[start],newstring[end] = newstring[end] ,newstring[start]
        start += 1
        end -=1
    return ' '.join(map(str,newstring))
    
print(reversewordsInstring("a good example"))