class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        curMax = nums[0]
        curMin = nums[0]
        maxx=nums[0]
        for i in range(1,len(nums)):
            curMax,curMin=max(curMax*nums[i],curMin*nums[i],nums[i]),min(curMin*nums[i],curMax*nums[i],nums[i])
            maxx=max(maxx,curMax)
        return max(maxx,curMax)