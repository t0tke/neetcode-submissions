class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        lst=[0]*(len(cost))
        lst[-1]=cost[-1]
        lst[-2]=cost[-2]

        for i in range(len(cost)-3,-1,-1):
            lst[i]=cost[i]+min(lst[i+1],lst[i+2])

        return min(lst[0],lst[1])