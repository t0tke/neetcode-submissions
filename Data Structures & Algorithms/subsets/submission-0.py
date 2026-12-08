class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ret = [[]]

        for x in nums:
            n = len(ret)

            for i in range(n):
                subset = ret[i].copy()
                subset.append(x)
                ret.append(subset)

        return ret