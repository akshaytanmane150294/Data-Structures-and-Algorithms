
def isValidPali(part):
    if part == part[::-1]:
        return True
    else:
        return False


def getAllString(newstr, result, ans):

    if len(newstr) == 0:
        ans.append(list(result))
        return

    for i in range(len(newstr)):
        part = newstr[0:i+1]
        if isValidPali(part):
            result.append(part)
            getAllString(newstr[i+1:], result, ans)
            result.pop()


def partition(newstring):
    result = []
    ans = []
    getAllString(newstring, result, ans)
    return ans


newstring = "aab"
print(partition(newstring))
