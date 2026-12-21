class Solution:
    def rob(self, nums: List[int]) -> int:
        
        lst=[0]*(len(nums)+1)
        if len(nums)>0: lst[-2]=nums[-1]
        if len(nums)>1: lst[-3]=nums[-2]

        for i in range(len(nums)-3,-1,-1):
            lst[i]=nums[i]+max(lst[i+2],lst[i+3])

        return max(lst[0],lst[1])