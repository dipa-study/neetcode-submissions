class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1 or prices == sorted(prices , reverse=True): return 0
        n = len(prices) 
        max_profit = 0
        for i in range(n - 1):
            cur_profit = 0
            eligible_sell = prices[i+1:]
            if max(eligible_sell) > prices[i]:
                cur_profit = max(eligible_sell) - prices[i]
            
            max_profit = max(max_profit, cur_profit)
        
        return max_profit