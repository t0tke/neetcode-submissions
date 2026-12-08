# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        q=deque()
        q.append((root, 0))
        ret=[]
        lst=[]
        while q:
            node=q.popleft()
            if node[1]==len(ret):
                lst.append(node[0].val)
            else:
                ret.append(lst)
                lst=[node[0].val]
            if node[0].left: q.append((node[0].left,node[1]+1))
            if node[0].right: q.append((node[0].right,node[1]+1))
        ret.append(lst)
        return ret
