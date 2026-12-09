# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        """ for given node:
        1. includes res from left
        2. includes res from right
        3. not includes from left but right
        4. not includes from right but left
        5. itself only
        
        if res from left sub tree is >= 0 includes it
        if res from right subtree is >= 0 includes it
        calculate max as we goes
        """
        res = float('-inf')
        # return the best sum we can get at node
        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal res
            if not node:
                return 0
            
            left, right = dfs(node.left), dfs(node.right)
            left, right = max(left, 0), max(right, 0)
            res = max(res, node.val + left + right)
            return node.val + max(left, right)
        dfs(root)
        return res