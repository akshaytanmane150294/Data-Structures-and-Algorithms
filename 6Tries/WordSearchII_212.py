

class TrieNode:
    def __init__(self):
        self.word = ''
        self.children = {}
        self.is_last_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.result = []
        self.directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

    def insert(self, data):
        node = self.root
        for char in data:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_last_word = True
        node.word = data

    def findWordsDFS(self, board, i, j, node):

        if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
            return
        if board[i][j] == '$' or board[i][j] not in node.children:
            return

        node = node.children[board[i][j]]
        if node.is_last_word:
            self.result.append(node.word)
            node.is_last_word = False

        temp = board[i][j]
        board[i][j] = '$'

        for di, dj in self.directions:
            new_i, new_j = i+di, j+dj
            self.findWordsDFS(board, new_i, new_j, node)

        board[i][j] = temp

    def findWords(self, board, words):
        n = len(board)
        m = len(board[0])
        node = self.root

        # insert data
        for word in words:
            self.insert(word)
        # Travers in the Grid
        for i in range(n):
            for j in range(m):
                ch = board[i][j]
                if ch in node.children:
                    self.findWordsDFS(board, i, j, node)
        return self.result


obj = Trie()
print(obj.findWords([["o", "a", "a", "n"], ["e", "t", "a", "e"],
                     ["i", "h", "k", "r"], ["i", "f", "l", "v"]], ["oath", "pea", "eat", "rain"]))
