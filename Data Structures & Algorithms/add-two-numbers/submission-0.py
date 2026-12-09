# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry, newHead, prev =0, None, None
        while l1 or l2:
            cur = ListNode()
            if prev:
                prev.next=cur
            count = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            carry = 1 if count > 9 else 0
            cur.val = count % 10
            if not newHead:
                newHead = cur
            prev=cur
            l1=l1.next if l1 else None
            l2=l2.next if l2 else None
        if carry:
            prev.next = ListNode(1,None)
        return newHead        

