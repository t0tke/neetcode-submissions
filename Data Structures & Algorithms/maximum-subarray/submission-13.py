class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prev=nums[0]
        maxx=nums[0]
        for i in range(1,len(nums)):
            maxx=max(prev+nums[i],nums[i],maxx)

            prev=max(prev+nums[i],nums[i])
        return maxx
