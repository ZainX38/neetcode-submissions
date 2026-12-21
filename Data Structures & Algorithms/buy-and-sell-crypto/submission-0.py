class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1     # l = buy, r = self
        best_profit = 0

        while r < len(prices):
            profit = prices[r] - prices[l]

            if profit > 0:
                # update best_profit with the greater value, if current or new profit
                best_profit = max(best_profit, profit)
            
            else:
                l = r
            
            r += 1

        return best_profit