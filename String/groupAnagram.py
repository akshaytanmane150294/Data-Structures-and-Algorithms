



def groupAnagram(group):
    hsh = {}
    for word in group:
        sortword = ''.join(sorted(word))
        if sortword not in hsh:
            hsh[sortword] = [word]
        else:
            hsh[sortword].append(word)
    return [value for key, value in hsh.items()]    
print(groupAnagram(["eat","tea","tan","ate","nat","bat"]))