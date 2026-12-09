# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        count = 0
        def dfs(cur, m) -> None:
            nonlocal count
            if not cur:
                return
            if m <= cur.val:
                count+=1
            dfs(cur.left, max(m, cur.val))
            dfs(cur.right, max(m, cur.val))
        dfs(root, float('-inf'))
        return count
