# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        st1, st2 = [p], [q]
        while st1 and st2:
            iter1, iter2 = st1.pop(), st2.pop()
            if not iter1 and not iter2:
                continue
            if (iter1 and not iter2) or (not iter1 and iter2):
                return False
            if iter1.val != iter2.val:
                return False
            st1.append(iter1.left)
            st2.append(iter2.left)
            st1.append(iter1.right)
            st2.append(iter2.right)
        return True
            