# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # find path from two node p, q back to root, and then find the "first" shared node from the path

        def getPath(root: TreeNode, node: TreeNode):
            st=[root]
            while st:
                cur = st[-1]
                if cur.val == node.val:
                    break
                elif node.val < cur.val:
                    st.append(cur.left)
                else:
                    st.append(cur.right)
            return st
        path1, path2 = getPath(root, p), getPath(root, q)
        seen=set()
        for i in range(min(len(path1), len(path2))):
            if path1[i].val == path2[i].val:
                continue
            else:
                return path1[i-1]
        return path1[-1] if len(path1) <= len(path2) else path2[-1]