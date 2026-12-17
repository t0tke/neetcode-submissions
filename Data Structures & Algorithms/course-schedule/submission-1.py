class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        lst = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            lst[a].append(b)

        state = [0] * numCourses

        def dfs(i):
            if state[i] == 1:
                return False

            if state[i] == 2:
                return True

            state[i] = 1

            for x in lst[i]:
                if not dfs(x):
                    return False

            state[i] = 2
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True