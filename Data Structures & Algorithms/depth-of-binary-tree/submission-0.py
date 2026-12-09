# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        res, st = 0, [(root, 1)]
        while st:
            cur, level = st.pop()
            res = max(res, level)
            if cur.left:
                st.append((cur.left, level + 1))
            if cur.right:
                st.append((cur.right, level + 1))
        return res