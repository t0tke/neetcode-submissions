class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        visited=set()
        lst=[[] for _ in range(n)]
        for i in range(len(edges)):
            lst[edges[i][0]].append(edges[i][1])
            lst[edges[i][1]].append(edges[i][0])

        def dfs(index):
            if index in visited: return
            visited.add(index)
            for node in lst[index]:
                dfs(node)
            return

        count = 0
        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i)
        return count