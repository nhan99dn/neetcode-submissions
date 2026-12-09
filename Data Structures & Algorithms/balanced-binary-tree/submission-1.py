# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node: Optional[TreeNode]) -> tuple[int, bool]: # height, if the tree is inbalance
            if not node:
                return 0, True
            leftH, lBal = height(node.left)
            rightH, rBal = height(node.right)
            return 1 + max(leftH, rightH), abs(leftH - rightH) <= 1 and lBal and rBal
        
        height, bal = height(root)
        return bal