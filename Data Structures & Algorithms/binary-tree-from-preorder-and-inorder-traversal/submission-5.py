# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:

        hashmap = {}

        for i in range(len(inorder)):
            hashmap[inorder[i]] = i

        self.preIndex = 0

        def dfs(left, right):
            if left > right:
                return None

            root = preorder[self.preIndex]
            self.preIndex += 1

            i = hashmap[root]

            node = TreeNode(root)
            node.left = dfs(left, i - 1)
            node.right = dfs(i + 1, right)

            return node

        return dfs(0, len(inorder) - 1)
