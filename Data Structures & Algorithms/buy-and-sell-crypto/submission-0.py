class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        cm=prices[0]
        n=len(prices)

        for i in range(n):
            if prices[i]<cm:
                cm=prices[i]
            profit = max(profit,prices[i]-cm)

        return profit