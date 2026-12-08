class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        cs=dict()
        maxx= 1 if nums else 0
        for x in nums:
            if x in cs or (x-1) in cs: continue
            count=1
            start=x
            cs[x]=1
            while((x+1) in s):
                if(x+1 in cs):
                    count+=cs[x+1]
                    break
                else:
                    count+=1
                    x+=1
            cs[start]=count
            if maxx<count: 
                maxx=count
            
        return maxx