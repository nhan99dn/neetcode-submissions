# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class NodeWrapper:
    def __init__(self, node):
        self.node = node

    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not len(lists):
            return None
        heap = []
        for lst in lists:
            if lst:
                heapq.heappush(heap, NodeWrapper(lst))
        head = heap[0].node if len(heap) else None
        prev = ListNode()
        while len(heap):
            low = heapq.heappop(heap)
            prev.next = low.node
            prev= low.node
            if not low.node.next:
                continue
            heapq.heappush(heap, NodeWrapper(low.node.next))
        return head