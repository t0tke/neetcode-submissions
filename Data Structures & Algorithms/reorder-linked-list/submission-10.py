# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow=head
        fast=head.next
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        prev=None
        curr=slow.next

        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt

        curr=head
        while prev:
            tmp1=curr.next
            tmp2=prev.next

            curr.next=prev
            prev.next=tmp1

            prev=tmp2
            curr=tmp1

        curr.next=None



        
