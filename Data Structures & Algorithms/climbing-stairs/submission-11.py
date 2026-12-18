class Solution:
    def climbStairs(self, n: int) -> int:
        lst = [0]*(n+1)
        lst[-1]=1
        lst[-2]=1
        if n-1==0: return lst[0]
        cur=n-2
        while cur>=0:
            lst[cur]=lst[cur+1]+lst[cur+2]
            cur-=1
        return lst[0]
        