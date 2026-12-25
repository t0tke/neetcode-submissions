class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prev=nums[0]
        maxx=nums[0]
        for i in range(1,len(nums)):
            prev=max(prev+nums[i],nums[i])
            maxx=max(prev,maxx)
        return maxx
