class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()

        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]: continue

            left=i+1
            right=len(nums)-1
            target=0-nums[i]

            while left<right:
                if nums[left]+nums[right]==target:
                    res.append([nums[i],nums[left],nums[right]])
                    while left<right and nums[left]==nums[left+1]:
                        left+=1
                    else:
                        left+=1
                elif nums[left]+nums[right]>target:
                    right-=1
                else:
                    left+=1
        return res


            