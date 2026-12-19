class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        lst=[-1]*(len(cost)+2)
        lst[-1]=0
        lst[-2]=0

        def dfs(i):
            if i>=len(cost): return 0
            if i+1 < len(cost) and lst[i+1]==-1: lst[i+1]=dfs(i+1)
            if i+2 < len(cost) and lst[i+2]==-1: lst[i+2]=dfs(i+2)
            lst[i]=cost[i]+min(lst[i+1],lst[i+2])
            return lst[i]

        dfs(0)
        return min(lst[0],lst[1])