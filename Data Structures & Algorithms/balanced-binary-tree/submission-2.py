# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.balanced=True

    def func(self, root: Optional[TreeNode])->int:
        if root is None: return -1
        left=1+self.func(root.left)
        right=1+self.func(root.right)
        if abs(left-right)>1: self.balanced=False
        return max(left,right)


    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.func(root)
        return self.balanced