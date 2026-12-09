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
        res = [root.val]
        # return the best sum we can get at node
        def dfs(root):
            if not root:
                return 0

            leftMax = dfs(root.left)
            rightMax = dfs(root.right)
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax, 0)

            res[0] = max(res[0], root.val + leftMax + rightMax)
            return root.val + max(leftMax, rightMax)
        dfs(root)
        return res[0]