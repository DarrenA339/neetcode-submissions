class Trie:
    def __init__(self):
        self.children = {}
        self.isWord = False
    def addword(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = Trie()
            cur = cur.children[c]

        cur.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = Trie()
        for word in words:
            root.addword(word)
        
        rows, cols = len(board), len(board[0])
        res, vis = set(), set()
        def dfs(r, c, node, word):
            if r < 0 or c < 0 or r == rows or c == cols or board[r][c] not in node.children or board[r][c] == "#":
                return

            node = node.children[board[r][c]]
            word += board[r][c]
            temp = board[r][c]
            board[r][c] = "#"

            if node.isWord:
                res.add(word)
            
            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)

            board[r][c] = temp

        for x in range(rows):
            for y in range(cols):
                dfs(x, y, root, "")
        
        return list(res)
            