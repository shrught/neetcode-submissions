class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # at each position we have 2 choices: use the current coin or skip it
        # use the current coin -> 
        # skip the current coin and use others ->
        coins.sort()
        memo = {}

        

        def dfs(i, amount):
            if amount == 0:
                return 1
            
            if i >= len(coins):
                return 0

            if (i, amount) in memo:
                return memo[(i, amount)]
            
            res = 0

            if amount >= coins[i]:
                res = dfs(i + 1, amount)
                res += dfs(i, amount - coins[i])
            
            memo[(i, amount)] = res
            return res
        
        return dfs(0, amount)
        

