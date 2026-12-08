"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # 1. Insert copied nodes
        curr = head

        while curr:
            copy = Node(curr.val)
            copy.next = curr.next
            curr.next = copy

            curr = copy.next

        # 2. Connect random pointers
        curr = head

        while curr:
            if curr.random:
                curr.next.random = curr.random.next

            curr = curr.next.next

        # 3. Separate the lists
        newHead = head.next
        curr = head

        while curr:
            copy = curr.next
            curr.next = copy.next

            if curr.next:
                copy.next = curr.next.next
            else:
                copy.next = None

            curr = curr.next

        return newHead