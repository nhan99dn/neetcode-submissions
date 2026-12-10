"""
Build out graph as we goes
"""

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        #keep track union parent of given node
        union = {i: i for i in range(1, len(edges) + 1)}

        def find(node) -> int:
            cur = node
            while cur != union[cur]:
                union[cur] = union[union[cur]]
                cur = union[cur]
            return cur

        for ori, dst in edges:
            root_ori = find(union[ori])
            root_dst = find(union[dst])
            if root_ori == root_dst: 
                return [ori, dst]
            union[root_dst] = root_ori
        return []