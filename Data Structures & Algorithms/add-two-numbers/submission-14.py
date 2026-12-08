# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        whole = 0
        rest = 0
        dummy = ListNode(0, None)
        curr = dummy
        while l1 or l2:

            val1=l1.val if l1 else 0
            val2=l2.val if l2 else 0

            total = val1 + val2 + whole


            if total >= 10:
                rest = total % 10
                whole = total // 10
            else:
                rest = total
                whole = 0
            curr.next = ListNode(rest, None)
            curr = curr.next

            if l1: l1=l1.next
            if l2: l2=l2.next
            
        if whole > 0:
            curr.next = ListNode(whole, None)

        return dummy.next
        

            