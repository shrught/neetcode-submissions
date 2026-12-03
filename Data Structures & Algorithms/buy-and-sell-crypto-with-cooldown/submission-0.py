class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # at each pos, either buy if we don't own any, sell if we own one.
        # if buy, substract the coin value and increment the index by 2 (cooldown)
        # if sell, we add the coin value
        # State: buying or selling
        # If buy -> i + 1
        # If sell -> i + 2

        dp = {} #key = (i, buying) val = max_profit

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            if (i, buying) in dp:
                return dp[(i, buying)]

            cooldown = dfs(i + 1, buying)
            
            if buying:
                buy = dfs(i + 1, not buying) - prices[i]
                dp[(i, buying)] = max(buy, cooldown)
            else:
                sell = dfs(i + 2, not buying) + prices[i]
                dp[(i, buying)] = max(sell, cooldown)

            return dp[(i, buying)]
        
        return dfs(0, True)
