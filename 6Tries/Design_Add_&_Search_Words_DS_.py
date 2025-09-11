
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_last_word = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, data):
        node = self.root
        for char in data:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_last_word = True

    def dotSearch(self, node, index, data):
        # Yha if Index=0 hoga or len of data 0 to return last node ka boolen
        if index == len(data):
            return node.is_last_word

        char = data[index]
        # Ager char . hua to
        if char == '.':
            for child in node.children.values():
                if self.dotSearch(child, index+1, data):
                    return True
            return False
        else:
            if char not in node.children:
                return False
            return self.dotSearch(node.children[char], index+1, data)

    def search(self, data):
        node = self.root
        self.dotSearch(node, 0, data)


wordDictionary = WordDictionary()
wordDictionary.insert("bad")
wordDictionary.insert("dad")
wordDictionary.insert("mad")
wordDictionary.search("pad")

wordDictionary.search(".ad")
wordDictionary.search("b..")
