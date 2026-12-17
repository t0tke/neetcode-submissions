class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n - 1:
            return False

        lst = [[] for _ in range(n)]

        for a, b in edges:
            lst[a].append(b)
            lst[b].append(a)

        visited = set()

        def dfs(i):
            if i in visited:
                return

            visited.add(i)

            for x in lst[i]:
                dfs(x)

        dfs(0)

        return len(visited) == n