class Solution:
    def climbStairs(self, n: int) -> int:
        lst = [0] * (n + 1)

        def dfs(i):
            if i == n:
                return 1
            elif i > n:
                return 0

            if lst[i] != 0:
                return lst[i]

            lst[i] = dfs(i + 1) + dfs(i + 2)
            return lst[i]

        return dfs(0)