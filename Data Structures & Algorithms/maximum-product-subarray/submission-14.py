class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        curMax = nums[0]
        curMin = nums[0]
        maxx=nums[0]
        for i in range(1,len(nums)):
            x=max(curMax*nums[i],curMin*nums[i],nums[i])
            y=min(curMin*nums[i],curMax*nums[i],nums[i])
            curMax=x
            curMin=y
            maxx=max(maxx,curMax)
        return max(maxx,curMax)