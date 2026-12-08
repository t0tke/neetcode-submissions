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
        while l1 and l2:
            if l1.val + l2.val + whole >= 10:
                rest = (l1.val + l2.val + whole) % 10
                whole = (l1.val + l2.val + whole) // 10
            else:
                rest = l1.val + l2.val + whole
                whole = 0
            curr.next = ListNode(rest, None)
            curr = curr.next
            l1 = l1.next
            l2 = l2.next

        while l1:
            if l1.val + whole >= 10:
                rest = (l1.val + whole) % 10
                whole = (l1.val + whole) // 10
            else:
                rest = l1.val + whole
                whole = 0
            curr.next = ListNode(rest, None)
            curr = curr.next
            l1 = l1.next

        while l2:
            if l2.val + whole >= 10:
                rest = (l2.val + whole) % 10
                whole = (l2.val + whole) // 10
            else:
                rest = l2.val + whole
                whole = 0
            curr.next = ListNode(rest, None)
            curr = curr.next
            l2 = l2.next
        if whole > 0:
            curr.next = ListNode(whole, None)

        return dummy.next
        

            