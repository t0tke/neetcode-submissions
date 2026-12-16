class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        minn=3
        q=deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    q.append([i,j,0])
        directions=[[0,1],[1,0],[0,-1],[-1,0]]

        while q:
            ni,nj,k=q.popleft()

            for di,dj in directions:
                if -1<ni+di<len(grid) and -1<nj+dj<len(grid[0]):
                    if grid[ni+di][nj+dj]==1:
                        grid[ni+di][nj+dj]=k-1
                        q.append([ni+di,nj+dj,k-1])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1: return -1
                minn=min(minn,grid[i][j])
        if minn>=0: return 0
        else: return -minn