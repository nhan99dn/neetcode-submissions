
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
        def dfs(idx: int, node: TreeNode) -> bool:
            for i in range(idx, len(word)):
                ch = word[i]
                if ch == ".":
                    # Generator expression (no brackets) stops as soon as one branch returns True
                    return any(dfs(i + 1, child) for child in node.hmap.values())
                if ch not in node.hmap:
                    return False
                node = node.hmap[ch]
            return node.isWord

        return dfs(0, self.root)
        
