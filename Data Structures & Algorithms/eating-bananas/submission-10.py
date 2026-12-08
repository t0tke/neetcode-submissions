import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left=1
        right=max(piles)
        best=0
        while left<=right:
            mid=(right+left)//2

            sum=0
            for x in piles:
                sum+=math.ceil(x/mid)
                if sum>h: break
            
            if sum>h:
                left=mid+1
            else:
                right=mid-1
                best=mid
        return best

