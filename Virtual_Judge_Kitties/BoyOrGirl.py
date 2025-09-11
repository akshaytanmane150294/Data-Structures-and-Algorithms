def boyOrGirl():
    new_hsh = []
    count = 0
    for new_str in string:
        if new_str not in new_hsh:
            count += 1
            new_hsh.append(new_str)
    if count % 2 == 0:
        return "CHAT WITH HER!"
    else:
        return "IGNORE HIM!"


string = str(input())
print(boyOrGirl())
