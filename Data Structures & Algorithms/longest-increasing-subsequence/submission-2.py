class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        lst=[-1001]*len(nums)
        def dfs(i):
            maxx=1
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    if lst[j]==-1001: lst[j]=dfs(j)
                    maxx = max(maxx, 1 + lst[j])
            lst[i]=maxx
            return lst[i]

        maxx=0
        for i in range(len(nums)):
            x = dfs(i) if lst[i]==-1001 else lst[i]
            maxx=max(maxx,x)
        return maxx