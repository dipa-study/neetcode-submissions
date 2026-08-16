class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #OPTIMAL 
        if len(prices) == 1 or prices == sorted(prices , reverse=True): return 0
        n = len(prices)
        min_price_so_far = prices[0]
        max_profit = 0
        for curr_price in range(1, n):
            curr_profit = 0

            if prices[curr_price] <= min_price_so_far:
                min_price_so_far = prices[curr_price]
            else:
                curr_profit = prices[curr_price] - min_price_so_far
            max_profit = max(max_profit, curr_profit)
        
        return max_profit


        # BRUTE FORCE
        # if len(prices) == 1 or prices == sorted(prices , reverse=True): return 0
        # n = len(prices) 
        # max_profit = 0
        # for i in range(n - 1):
        #     cur_profit = 0
        #     eligible_sell = prices[i+1:]
        #     if max(eligible_sell) > prices[i]:
        #         cur_profit = max(eligible_sell) - prices[i]
            
        #     max_profit = max(max_profit, cur_profit)
        
        # return max_profit