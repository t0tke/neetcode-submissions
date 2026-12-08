# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.maxx=-1
    def func(self,root: Optional[TreeNode]) -> int:
        if root is None: return -1
        left=1+self.func(root.left)
        right=1+self.func(root.right)
        self.maxx = max(self.maxx,right+left)
        return max(left,right)
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.func(root)
        return self.maxx

