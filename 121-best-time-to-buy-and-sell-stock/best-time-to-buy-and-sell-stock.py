class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l,r=0,1
        maxp=0

        while r<len(prices):
            if prices[l]<prices[r]:
                maxp=max((prices[r]-prices[l]),maxp)
            else:
                l=r
            r+=1
        return maxp