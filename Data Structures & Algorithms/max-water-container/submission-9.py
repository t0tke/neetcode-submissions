class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res=[]
        left=0
        right=len(heights)-1
        maxx=0
        while left<right:

            minn=min(heights[left],heights[right])
            length=right-left

            if maxx<length*minn: maxx=length*minn

            if heights[left]*(right-left)>heights[right]*(right-left):
                right-=1
            else:
                left += 1
        return maxx
        