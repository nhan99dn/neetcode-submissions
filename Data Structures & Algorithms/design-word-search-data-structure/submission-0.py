
class TreeNode:
    def __init__(self, ch: str):
        self.ch = ch
        self.hmap = {}
        self.isWord = False

class WordDictionary:

    def __init__(self):
        self.root = TreeNode(".")

    def addWord(self, word: str) -> None:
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
        for i, ch in enumerate(word):
            # wildcard
            if ch == ".":
                return any(
                    [
                        self.searchWithRoot(node, word[i+1:]) for node in cur.hmap.values()
                    ]
                )
            if ch not in cur.hmap:
                return False
            cur = cur.hmap[ch]
        return cur.isWord
    
    def searchWithRoot(self, root: Optional[TreeNode], word: str) -> bool:
        cur = root
        for i, ch in enumerate(word):
            # wildcard
            if ch == ".":
                return any(
                    [
                        self.searchWithRoot(node, word[i+1:]) for node in cur.hmap.values()
                    ]
                )
            if ch not in cur.hmap:
                return False
            cur = cur.hmap[ch]
        return cur.isWord
        
