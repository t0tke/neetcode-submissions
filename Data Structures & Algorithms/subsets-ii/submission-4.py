class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:

        res=[]
        nums.sort()
        def sub(i,cur):
            if i==len(nums):
                res.append(cur.copy())
                return
            cur.append(nums[i])
            sub(i+1,cur)
            cur.pop()
            while i<len(nums)-1 and nums[i]==nums[i+1]:
                i+=1
            sub(i+1,cur)
            return

        sub(0,[])
        return res