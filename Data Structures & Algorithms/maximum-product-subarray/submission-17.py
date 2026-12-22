class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMax = curMin = maxx = nums[0]

        for x in nums[1:]:
            curMax, curMin = (
                max(curMax * x, curMin * x, x),
                min(curMax * x, curMin * x, x)
            )

            maxx = max(maxx, curMax)

        return maxx