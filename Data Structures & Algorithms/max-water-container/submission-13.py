class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxx = 0

        while left < right:
            minn = min(heights[left], heights[right])
            length = right - left

            maxx = max(maxx, length * minn)

            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1

        return maxx
        