# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        self.point=0

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        while head:
            head.point+=1
            if head.point>1: return True
            head=head.next
        return False
