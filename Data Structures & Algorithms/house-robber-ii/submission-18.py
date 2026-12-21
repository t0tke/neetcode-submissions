class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums)==1: return nums[0]

        def robSliced(arr: List[int]) -> int:
            rob1,rob2=0,0
            for i in range(len(arr)-1,-1,-1):
                x=max(arr[i]+rob2,rob1)
                rob2=rob1
                rob1=x
            return rob1
        

        return max(robSliced(nums[0:len(nums)-1]),robSliced(nums[1::]))