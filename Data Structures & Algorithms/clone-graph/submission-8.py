"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        allNodes = dict()
        head = None

        def dfs(cur_node):
            nonlocal head
            if cur_node is None: return
            if cur_node.val in allNodes: return
            allNodes[cur_node.val] = Node(cur_node.val)
            if not head: head=allNodes[cur_node.val]

            for neighbor in cur_node.neighbors:
                dfs(neighbor)

            for neighbor in cur_node.neighbors:
                allNodes[cur_node.val].neighbors.append(allNodes[neighbor.val])

        dfs(node)
        return head