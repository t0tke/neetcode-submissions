class Solution:
    def rob(self, nums: List[int]) -> int:
        one, two = 0, 0

        for i in range(len(nums)-1, -1, -1):
            one, two = max(nums[i] + two, one), one

        return one