# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        left=head
        prev=None
        right=head
        for i in range(n):
            right=right.next
        
        while right:
            prev=left
            left=left.next
            right=right.next
        
        if not prev: return left.next
        else:
            prev.next=left.next
            return head
        
        
        

                
        
