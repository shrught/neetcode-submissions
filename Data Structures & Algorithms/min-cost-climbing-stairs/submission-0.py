class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        # at each position, we have two choices, take 1 step or take 2 steps further. 
        memo = [-1] * len(cost)

        def dp(i):
            if i >= len(cost):
                return 0

            if memo[i] != -1:
                return memo[i]
            memo[i] = cost[i] + min(dp(i + 1), dp(i + 2))
            return memo[i]
        
        return min(dp(0), dp(1))
