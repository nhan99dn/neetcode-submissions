"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        st = [node]
        newNodeMap = {}
        processed = set()
        while st:
            cur = st.pop()
            if cur.val in processed:
                continue
            # create new node
            if cur.val not in newNodeMap:
                newNodeMap[cur.val] = Node(cur.val)
            newCur = newNodeMap[cur.val]
            # copies neighbor, create new node as we goes
            for neighbor in cur.neighbors:
                if neighbor.val not in newNodeMap:
                    newNodeMap[neighbor.val] = Node(neighbor.val)
                newCur.neighbors.append(newNodeMap[neighbor.val])
                st.append(neighbor)
            processed.add(newCur.val)
        return newNodeMap[node.val]

        