# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def makeArrays(self,root: Optional[TreeNode],arr: None) -> None:
        if root is None:
            arr.append(None)
            return
        arr.append(root.val)
        self.makeArrays(root.left, arr)
        self.makeArrays(root.right, arr)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.arrRoot=[]
        self.arrSub=[]
        self.makeArrays(root,self.arrRoot)
        self.makeArrays(subRoot,self.arrSub)
        print(self.arrSub,self.arrRoot)
        for i in range(len(self.arrRoot)):
            if len(self.arrRoot)-i<len(self.arrSub): return False

            for j in range(len(self.arrSub)):
                if self.arrRoot[i+j]!=self.arrSub[j]: break
            else: return True
        return False