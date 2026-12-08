# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.count=0

    def funcPrevMax(self, root: TreeNode, maxx: int) -> None:
        if not root: return
        if root.val>=maxx: self.count+=1
        maxx=max(root.val,maxx)
        self.funcPrevMax(root.left,maxx)
        self.funcPrevMax(root.right,maxx)



    def goodNodes(self, root: TreeNode) -> int:
        self.funcPrevMax(root,-101)
        return self.count