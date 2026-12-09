# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def removeNthRec(cur: ListNode, n: List) -> ListNode:
            if not cur:
                return None
            cur.next = removeNthRec(cur.next, n)
            n[0] -= 1
            if n[0] == 0:
                return cur.next
            return cur
        return removeNthRec(head, [n])
