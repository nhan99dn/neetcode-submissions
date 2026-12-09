class TreeNode:
    def __init__(self, ch: str):
        self.ch = ch
        self.hmap = {}
        self.isWord = False

class PrefixTree:

    def __init__(self):
        self.root = TreeNode(".")

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch in cur.hmap:
                cur = cur.hmap[ch]
                continue
            cur.hmap[ch] = TreeNode(ch)
            cur = cur.hmap[ch]
        cur.isWord = True

    def search(self, word: str) -> bool:
        cur = self.root
        for ch in word:
            if ch not in cur.hmap:
                return False
            cur = cur.hmap[ch]
        return cur.isWord

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for ch in prefix:
            if ch not in cur.hmap:
                return False
            cur = cur.hmap[ch]
        return True
        