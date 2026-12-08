class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=0
        right=len(nums)-1

        while left<=right:
            mid=(left+right)//2

            if nums[mid]==target: return mid
            else:
                if nums[mid]>nums[-1] and target<=nums[-1]: left=mid+1
                elif nums[mid]<nums[-1] and target>nums[-1]: right=mid-1
                else:
                    if nums[mid]>target:
                        right=mid-1
                    else: 
                        left=mid+1
        return -1 
                    