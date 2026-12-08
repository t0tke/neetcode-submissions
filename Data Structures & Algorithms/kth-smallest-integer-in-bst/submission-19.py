# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.minn=-1
        self.k=k

        def findSmallest(root):
            if not root or self.k==0: return
            findSmallest(root.left)
            if self.k==0: return
            self.k-=1
            if self.k==0: self.minn=root.val
            findSmallest(root.right)
            return
        
        findSmallest(root)
        return self.minn