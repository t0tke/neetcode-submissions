class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:

        def dfs(i):
            if i == len(nums):
                return [[]]

            retlist = dfs(i + 1)

            for j in range(len(retlist)):
                x = retlist[j].copy()
                x.append(nums[i])
                retlist.append(x)

            return retlist

        return dfs(0)