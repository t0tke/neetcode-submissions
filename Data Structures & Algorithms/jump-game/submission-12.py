class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i=0
        while i<len(nums):
            if nums[i]+i>=len(nums)-1: return True
            for j in range(i+1,i+nums[i]+1):
                if nums[j]+j>i+nums[i]:
                    i=j
                    break
            else:
                i=i+nums[i]
            if nums[i]==0: return False