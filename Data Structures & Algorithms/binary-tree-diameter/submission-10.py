# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.prev = 0
        self.maxx=-1
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None: return -1
        self.prev+=1
        left=1+self.diameterOfBinaryTree(root.left)
        right=1+self.diameterOfBinaryTree(root.right)
        self.prev-=1
        self.maxx = max(self.maxx,left + self.prev, right + self.prev,right+left)
        if self.prev==0: return self.maxx
        else: return max(left,right)
