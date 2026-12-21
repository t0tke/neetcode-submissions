class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums)==1: return nums[0]

        def robSliced(arr: List[int]) -> List[int]:
            lst=[0]*(len(arr)+1)
            if len(arr)>0: lst[-2]=arr[-1]
            if len(arr)>1: lst[-3]=arr[-2]

            for i in range(len(arr)-3,-1,-1):
                lst[i]=arr[i]+max(lst[i+2],lst[i+3])
            return lst
        
        lst1=robSliced(nums[0:len(nums)-1])
        lst2=robSliced(nums[1::])

        return max(lst1[0],lst1[1],lst2[0],lst2[1])