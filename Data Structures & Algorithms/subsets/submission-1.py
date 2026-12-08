class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:

        def dfs(i):
            if i == len(nums): return [[]]
            retlist=dfs(i+1)
            dc=deepcopy(retlist)
            for x in dc:
                x.append(nums[i])
                retlist.append(x)
            return retlist

        return dfs(0)