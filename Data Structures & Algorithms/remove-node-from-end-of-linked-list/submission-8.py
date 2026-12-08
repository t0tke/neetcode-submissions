# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev=None
        curr=head
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        
        curr=prev
        head=prev
        prev=None
        count=0
        while curr:
            count+=1
            if count==n:
                if not prev: head=curr.next
                else: 
                    prev.next=curr.next
                break
            prev=curr
            curr=curr.next
        
        curr=head
        prev=None
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        
        return prev

                
        
