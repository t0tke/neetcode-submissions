class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxx=0
        minn=prices[0]
        for i in range(1,len(prices)):
            if maxx<(prices[i]-minn):
                maxx=prices[i]-minn
            if minn>prices[i]: minn=prices[i]
        return maxx