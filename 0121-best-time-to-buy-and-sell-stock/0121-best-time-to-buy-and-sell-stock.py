class Solution(object):
    def maxProfit(self, prices):
        
        n = len(prices)

        buy_price = prices[0]
        profit = 0

        for i in range(1,n):
            if  prices[i] < buy_price:
                buy_price = prices[i]
            elif prices[i] - buy_price > profit:
                profit = prices[i] - buy_price
        return profit 
        
        