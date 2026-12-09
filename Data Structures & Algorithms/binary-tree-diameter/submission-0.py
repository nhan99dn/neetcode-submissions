# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.seen = {}
    def height(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        if root in self.seen:
            return self.seen[root] 
        self.seen[root] = 1 + max(self.height(root.left), self.height(root.right))
        return self.seen[root]

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return max(self.height(root.left) + self.height(root.right), self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))
        
        

        
