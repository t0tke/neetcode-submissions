from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: list[list[int]]) -> None:
        n, m = len(grid), len(grid[0])
        INF = 2147483647
        q = deque()

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    q.append((i, j))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q:
            i, j = q.popleft()

            for di, dj in directions:
                ni, nj = i + di, j + dj

                if 0 <= ni < n and 0 <= nj < m:
                    if grid[ni][nj] == INF:
                        grid[ni][nj] = grid[i][j] + 1
                        q.append((ni, nj))