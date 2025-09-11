
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, data):
        node = self.root
        for char in data:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, data):
        node = self.root
        for char in data:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def start_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


obj = Trie()
obj.insert("apple")
obj.search("apple")
obj.search("app")
