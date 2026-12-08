# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        n = 0
        curr = head
        while curr:
            n += 1
            curr = curr.next

        first = head
        while n > 2:
            second = first.next
            tail = second.next

            while tail.next and tail.next.next!=first:
                tail = tail.next
            first.next = tail
            tail.next = second
            first=second
            n -= 2
            if n==1: second.next=None
            elif n==2: second.next.next=None



        
