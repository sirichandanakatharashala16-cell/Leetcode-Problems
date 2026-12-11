# Best time to buy and sell stock

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_p=prices[0]
        max_p=0
        for i in range(len(prices)):
            if prices[i]<min_p:
                min_p=prices[i]
            profit=prices[i]-min_p
            if profit>max_p:
                max_p=profit
        return max_p
                
        
