
import collections
from collections import deque


def wordLadder(beginword, endword, wordlist):
    if endword not in wordlist:
        return 0

    hsh = collections.defaultdict(list)
    wordlist.append(beginword)
    for word in wordlist:
        for j in range(len(word)):
            pattern = word[:j] + "*" + word[j+1:]
            hsh[pattern].append(word)

    visit = set([beginword])
    que = deque([beginword])
    res = 1
    while que:
        for i in range(len(que)):
            word = que.popleft()
            if word == endword:
                return res
            for j in range(len(word)):
                pattern = word[:j]+"*"+word[j+1:]
                for neighbor in hsh[pattern]:
                    if neighbor not in visit:
                        visit.add(neighbor)
                        que.append(neighbor)
        res += 1
    return 0


# beginword = "hit"
# endword = "cog"
# wordlist = ["hot", "dot", "dog", "lot", "log", "cog"]

beginword = "abc"
endword = "acb"
wordlist = ["abd", "acd", "acj", "aab", "cbb"]
print(wordLadder(beginword, endword, wordlist))
