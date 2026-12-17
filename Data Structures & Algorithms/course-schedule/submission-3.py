class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        lst = [[] for i in range(numCourses)]

        for i in range(len(prerequisites)):
            lst[prerequisites[i][0]].append(prerequisites[i][1])

        visited=set()

        def dfs(index,path):
            for x in lst[index]:
                if x in path: return False
                if x in visited: continue
                path.add(x)
                if not dfs(x,path): return False
                path.remove(x)
            visited.add(index)
            return True

        for i in range(numCourses):
            if i not in visited:        
                if not dfs(i, {i}): return False
        return True