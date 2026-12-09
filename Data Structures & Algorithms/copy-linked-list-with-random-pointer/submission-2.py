"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        seen, cur = {}, head
        # first pass
        while cur:
            if cur not in seen:
                seen[cur] = Node(cur.val, None, None)
            cur=cur.next
        
        #second pass
        cur = head
        while cur:
            seen[cur].random = seen[cur.random] if cur.random else None
            seen[cur].next= seen[cur.next] if cur.next else None
            cur = cur.next
        return seen[head] if head else None

        