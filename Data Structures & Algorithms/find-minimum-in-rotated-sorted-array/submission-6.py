class Solution:
    def findMin(self, nums: List[int]) -> int:
        left=0
        right=len(nums)-1
        minn=1001
        while left<=right:
            mid=(left+right)//2

            if nums[mid]>nums[right]:
                left=mid+1
            else:
                right=mid-1
                minn=min(minn,nums[mid])
        return minn