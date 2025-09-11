
import collections
from collections import deque


def wordLadder(startword, endword, ar):
    if startword == endword:
        return 1
    hsh = collections.defaultdict(list)
    n = len(startword)
    for word in ar:
        for j in range(n):
            pattern = word[:j]+"*"+word[j+1:]
            hsh[pattern].append(word)

    visit = set([startword])
    que = deque([(startword, 1)])

    while que:
        word, level = que.popleft()
        for j in range(n):
            pattern = word[:j]+"*"+word[j+1:]
            for adjacent in hsh.get(pattern, []):
                if adjacent == endword:
                    return level+1
                if adjacent not in visit:
                    visit.add(adjacent)
                    que.append((adjacent, level + 1))
    return -1


beginword = "abc"
endword = "acb"
wordlist = ["abd", "acd", "acj", "aab", "cbb"]
print(wordLadder(beginword, endword, wordlist))
