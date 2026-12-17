class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        lst = [[] for i in range(n)]

        for i in range(len(edges)):
            lst[edges[i][0]].append(edges[i][1])
            lst[edges[i][1]].append(edges[i][0])

        visited=set()

        def dfs(index,path,prev):
            for x in lst[index]:
                if x==prev: continue
                if x in path: return False
                if x in visited: continue
                path.add(x)
                if not dfs(x,path,index): return False
                path.remove(x)
            visited.add(index)
            return True

        if not dfs(0, {0}, -1): return False
        if len(visited) == n: return True
        else: return False